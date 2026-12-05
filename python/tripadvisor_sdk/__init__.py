"""Unofficial Tripadvisor API client for Python.

Trip-planning data from Tripadvisor: geo search plus attractions, restaurants and hotels by location (geo_id), with ratings, reviews, price and coordinates. Resolve a place name with /search, then list with /attractions, /restaurants, /hotels.

Not affiliated with Tripadvisor. Endpoint reference: https://maviapi.com/apis/tripadvisor
"""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Optional

__version__ = "0.1.0"
__all__ = ["TripadvisorClient", "ApiError", "DEMO_KEY"]

DEMO_KEY = "mvk_test_playground_5f3c1a8d"


class ApiError(Exception):
    """An error status answered by the API."""

    def __init__(self, status: int, code: str, message: str) -> None:
        super().__init__(f"{status} {code}: {message}")
        self.status = status
        self.code = code
        self.message = message


class TripadvisorClient:
    """Tripadvisor API client.

    With no api_key it uses the MAVIAPI_API_KEY environment variable, then the
    shared demo key.
    """

    def __init__(
        self,
        api_key: Optional[str] = None,
        *,
        base_url: Optional[str] = None,
        timeout: float = 120.0,
    ) -> None:
        self.api_key = api_key or os.environ.get("MAVIAPI_API_KEY") or DEMO_KEY
        root = base_url or os.environ.get("MAVIAPI_BASE_URL") or "https://api.maviapi.com"
        self.base_url = root.rstrip("/") + "/v1/sites/tripadvisor"
        self.timeout = timeout

    def attractions(self, *, geo: Optional[str] = None, page: Optional[int] = None, limit: Optional[int] = None, offset: Optional[int] = None, fields: Optional[str] = None, cursor: Optional[str] = None, max_age: Optional[int] = None) -> Dict[str, Any]:
        """
        Top attractions in a location in traveler-favorite order, 30 per page.

        Page N holds ranks 30*(N-1)+1 to 30*N. The location's geo_id is returned too.

        Each successful request uses 5 credits.

        An answer is kept up to 6 hours and given again to the same request; `age` (or the
        `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
        `max_age=0` to read the site now.

        Parameters:
          geo (string): TripAdvisor geo_id of the city, region or country (from /search),
            e.g. 187147 for Paris
          page (integer): 1-based page of 30 results (page N holds ranks 30*(N-1)+1 to
            30*N)
          limit (integer): Rows in one page, 1 to 200 (default 50)
          offset (integer): Rows to skip before the page starts (default 0)
          fields (string): Row fields to keep in a list answer, comma separated (at most
            50). A dot reaches into an object, or into each object of an array (venue.city).
            A name no row has is a 400 that lists the fields a row has
          cursor (string): pagination.next_cursor of the previous page, sent with the same
            other params: the next page of the same stored copy of the list, so a walk never
            skips or repeats a row when the cache refreshes or the site reorders. A cursor
            for other params is 400 invalid_cursor; a copy that is gone is 410
            cursor_expired (start again without cursor)
          max_age (integer): Serve a stored answer only when it was read at most this many
            seconds ago (0 to 86400); older, the site is read again. Without it a stored
            answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
            refresh=true. Any other value is 400 invalid_max_age
        """
        return self._get("/attractions", {"geo": geo, "page": page, "limit": limit, "offset": offset, "fields": fields, "cursor": cursor, "max_age": max_age})

    def attractions_reviewed(self, *, geo: Optional[str] = None, page: Optional[int] = None, category: Optional[str] = None, max_age: Optional[int] = None) -> Dict[str, Any]:
        """
        Reviewed attractions in a location in traveler-favorite order, 30 site ranks per
        page, optionally limited to one category.

        Attractions with no reviews yet are left out, so a page can hold fewer than 30. Also
        returns the total count, whether a next page exists and the categories the location
        offers with their counts.

        Each successful request uses 5 credits.

        An answer is kept up to 6 hours and given again to the same request; `age` (or the
        `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
        `max_age=0` to read the site now.

        Parameters:
          geo (string): TripAdvisor geo_id of the city, region or country (from /search),
            e.g. 293974 for Istanbul
          page (integer): 1-based page of 30 site ranks (page N covers ranks 30*(N-1)+1 to
            30*N)
          category (string): optional category id: 47 Sights & Landmarks, 49 Museums, 57
            Nature & Parks, 56 Fun & Games, 20 Nightlife, 40 Spas & Wellness, 41 Classes &
            Workshops, 48 Zoos & Aquariums, 52 Water & Amusement Parks, 53 Casinos &
            Gambling, 55 Boat Tours & Water Sports
          max_age (integer): Serve a stored answer only when it was read at most this many
            seconds ago (0 to 86400); older, the site is read again. Without it a stored
            answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
            refresh=true. Any other value is 400 invalid_max_age
        """
        return self._get("/attractions-reviewed", {"geo": geo, "page": page, "category": category, "max_age": max_age})

    def explore(self, *, q: Optional[str] = None, kind: Optional[str] = None, reviews: Optional[int] = None, page: Optional[int] = None, limit: Optional[int] = None, offset: Optional[int] = None, fields: Optional[str] = None, cursor: Optional[str] = None, max_age: Optional[int] = None) -> Dict[str, Any]:
        """
        Trip planner in one call: a place name or geo_id resolved to its location, then its
        attractions, hotels or restaurants listed 30 per page.

        Rows are those of /attractions-reviewed, /hotels or /restaurants-filtered plus type
        and geo_id. Can attach the newest 15 reviews to the top N rows. An ambiguous or
        unknown name answers 400 with the candidate places.

        Each successful request uses 5 credits.

        An answer is kept up to 6 hours and given again to the same request; `age` (or the
        `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
        `max_age=0` to read the site now.

        Parameters:
          q (string): place name (city, region or country), qualified with its region or
            country when several places share the name ("Paris, France", "Paris, Texas"), or
            a numeric geo_id; case and accents are ignored
          kind (string): what to list: attractions, hotels or restaurants. One of:
            attractions, hotels, restaurants
          reviews (integer): attach the first page of reviews (15) to the top N rows of
            the page, 0 to 5; a failed lookup leaves that row's reviews null
          page (integer): 1-based page of 30 (page N holds ranks 30*(N-1)+1 to 30*N); up
            to 333 for restaurants, 1000 otherwise
          limit (integer): Rows in one page, 1 to 200 (default 50)
          offset (integer): Rows to skip before the page starts (default 0)
          fields (string): Row fields to keep in a list answer, comma separated (at most
            50). A dot reaches into an object, or into each object of an array (venue.city).
            A name no row has is a 400 that lists the fields a row has
          cursor (string): pagination.next_cursor of the previous page, sent with the same
            other params: the next page of the same stored copy of the list, so a walk never
            skips or repeats a row when the cache refreshes or the site reorders. A cursor
            for other params is 400 invalid_cursor; a copy that is gone is 410
            cursor_expired (start again without cursor)
          max_age (integer): Serve a stored answer only when it was read at most this many
            seconds ago (0 to 86400); older, the site is read again. Without it a stored
            answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
            refresh=true. Any other value is 400 invalid_max_age
        """
        return self._get("/explore", {"q": q, "kind": kind, "reviews": reviews, "page": page, "limit": limit, "offset": offset, "fields": fields, "cursor": cursor, "max_age": max_age})

    def geo(self, *, geo: Optional[str] = None, ids: Optional[str] = None, max_age: Optional[int] = None) -> Dict[str, Any]:
        """
        One TripAdvisor geo location (city, district, region, country, continent) with its
        chain of parent locations, nearest first.

        ancestors run from the nearest parent up to the continent, with "World" left out;
        ancestors_complete is false if the chain could not be followed all the way up.
        coordinates are null where the site gives none. With `ids`, returns {"results":
        [...]}, one record per id in the order given; an id that fails comes back as
        {"geo_id", "error"}.

        Each successful request uses 5 credits.

        An answer is kept up to 6 hours and given again to the same request; `age` (or the
        `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
        `max_age=0` to read the site now.

        Parameters:
          geo (string): TripAdvisor geo_id of the location, e.g. 15300585 (Muratpasa),
            297962 (Antalya), 293969 (Türkiye)
          ids (string): comma-separated list of up to 20 geo_ids; when given, overrides
            `geo` and returns one record per id
          max_age (integer): Serve a stored answer only when it was read at most this many
            seconds ago (0 to 86400); older, the site is read again. Without it a stored
            answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
            refresh=true. Any other value is 400 invalid_max_age
        """
        return self._get("/geo", {"geo": geo, "ids": ids, "max_age": max_age})

    def hotel_offers(self, *, geo: Optional[str] = None, checkInDate: Optional[str] = None, checkOutDate: Optional[str] = None, adults: Optional[int] = None, rooms: Optional[int] = None, childrenAges: Optional[str] = None, limit: Optional[int] = None, offset: Optional[int] = None, fields: Optional[str] = None, cursor: Optional[str] = None, max_age: Optional[int] = None) -> Dict[str, Any]:
        """
        Live hotel price offers for a location and stay dates: the first 30 hotels in
        traveler-ranked order.

        Prices are nightly, in USD, as the site shows them: the lowest partner offer and the
        featured partner's offer.

        Each successful request uses 5 credits.

        An answer is kept up to 6 hours and given again to the same request; `age` (or the
        `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
        `max_age=0` to read the site now.

        Parameters:
          geo (string): TripAdvisor geo_id (from /search), e.g. 187147 for Paris
          checkInDate (string): check-in date, YYYY-MM-DD (default: 30 days from today)
          checkOutDate (string): check-out date, YYYY-MM-DD (default: check-in + 2 nights)
          adults (integer): number of adults
          rooms (integer): number of rooms
          childrenAges (string): comma-separated children ages, e.g. 4,9
          limit (integer): Rows in one page, 1 to 200 (default 50)
          offset (integer): Rows to skip before the page starts (default 0)
          fields (string): Row fields to keep in a list answer, comma separated (at most
            50). A dot reaches into an object, or into each object of an array (venue.city).
            A name no row has is a 400 that lists the fields a row has
          cursor (string): pagination.next_cursor of the previous page, sent with the same
            other params: the next page of the same stored copy of the list, so a walk never
            skips or repeats a row when the cache refreshes or the site reorders. A cursor
            for other params is 400 invalid_cursor; a copy that is gone is 410
            cursor_expired (start again without cursor)
          max_age (integer): Serve a stored answer only when it was read at most this many
            seconds ago (0 to 86400); older, the site is read again. Without it a stored
            answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
            refresh=true. Any other value is 400 invalid_max_age
        """
        return self._get("/hotel-offers", {"geo": geo, "checkInDate": checkInDate, "checkOutDate": checkOutDate, "adults": adults, "rooms": rooms, "childrenAges": childrenAges, "limit": limit, "offset": offset, "fields": fields, "cursor": cursor, "max_age": max_age})

    def hotel_offers_all(self, *, hotel_id: Optional[str] = None, checkin: Optional[str] = None, checkout: Optional[str] = None, adults: Optional[int] = None, rooms: Optional[int] = None, currency: Optional[str] = None, max_age: Optional[int] = None) -> Dict[str, Any]:
        """
        Every booking-site offer Tripadvisor lists for one hotel and stay (the full "View
        all deals" list), cheapest first.

        Also returns the hotel, the stay, whether partners had finished answering and the
        partners with no availability. free_cancellation is true when the partner shows it,
        else null. url is Tripadvisor's redirect link to the partner's property page for
        these dates and guests (url_type tripadvisor_clickout); the partner's own URL is not
        handed out. Partners shown can vary with the visitor's country.

        Each successful request uses 5 credits.

        An answer is kept up to 6 hours and given again to the same request; `age` (or the
        `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
        `max_age=0` to read the site now.

        Parameters:
          hotel_id (string): Tripadvisor location id of the hotel (the d-number in a
            Hotel_Review URL, or id from /hotels), e.g. 228694
          checkin (string): check-in date, YYYY-MM-DD, today or later (default: 30 days
            from today)
          checkout (string): check-out date, YYYY-MM-DD, after checkin, at most 30 nights
            (default: checkin + 2 nights)
          adults (integer): number of adults (1-16)
          rooms (integer): number of rooms (1-8)
          currency (string): ISO 4217 currency code for the prices, e.g. USD, EUR, GBP
          max_age (integer): Serve a stored answer only when it was read at most this many
            seconds ago (0 to 86400); older, the site is read again. Without it a stored
            answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
            refresh=true. Any other value is 400 invalid_max_age
        """
        return self._get("/hotel-offers-all", {"hotel_id": hotel_id, "checkin": checkin, "checkout": checkout, "adults": adults, "rooms": rooms, "currency": currency, "max_age": max_age})

    def hotel_offers_every_hotel(self, *, geo: Optional[str] = None, checkInDate: Optional[str] = None, checkOutDate: Optional[str] = None, adults: Optional[int] = None, rooms: Optional[int] = None, childrenAges: Optional[str] = None, currency: Optional[str] = None, sort: Optional[str] = None, max_age: Optional[int] = None) -> Dict[str, Any]:
        """
        Live hotel offers for a location and stay dates: every hotel the location lists, in
        the chosen order, priced in the requested currency.

        Sponsored placements are left out. Offer prices are nightly including mandatory
        fees, and null when no partner has availability. Also returns the site's hotel count
        for the location and whether partner offers had finished loading.

        Each successful request uses 5 credits.

        An answer is kept up to 6 hours and given again to the same request; `age` (or the
        `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
        `max_age=0` to read the site now.

        Parameters:
          geo (string): TripAdvisor geo_id (from /search), e.g. 187147 Paris, 60763 New
            York City
          checkInDate (string): check-in date, YYYY-MM-DD, today or later (default: 30
            days from today)
          checkOutDate (string): check-out date, YYYY-MM-DD, after checkInDate (default:
            checkInDate + 2 nights)
          adults (integer): number of adults (1-16)
          rooms (integer): number of rooms (1-8)
          childrenAges (string): comma-separated children ages 0-17, e.g. 4,9
          currency (string): ISO 4217 currency code for the prices, e.g. USD, EUR, GBP,
            TRY
          sort (string): POPULARITY (traveler ranked), BEST_VALUE, PRICE_LOW_TO_HIGH or
            DISTANCE (to the city center). One of: POPULARITY, BEST_VALUE,
            PRICE_LOW_TO_HIGH, DISTANCE
          max_age (integer): Serve a stored answer only when it was read at most this many
            seconds ago (0 to 86400); older, the site is read again. Without it a stored
            answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
            refresh=true. Any other value is 400 invalid_max_age
        """
        return self._get("/hotel-offers-every-hotel", {"geo": geo, "checkInDate": checkInDate, "checkOutDate": checkOutDate, "adults": adults, "rooms": rooms, "childrenAges": childrenAges, "currency": currency, "sort": sort, "max_age": max_age})

    def hotels(self, *, geo: Optional[str] = None, page: Optional[int] = None, limit: Optional[int] = None, offset: Optional[int] = None, fields: Optional[str] = None, cursor: Optional[str] = None, max_age: Optional[int] = None) -> Dict[str, Any]:
        """
        Hotels and other lodging in a location, 30 per page in traveler-ranked order.

        Sponsored placements are left out. The price is a typical undated USD nightly price
        band. Also returns the total number of hotels the location holds.

        Each successful request uses 5 credits.

        An answer is kept up to 6 hours and given again to the same request; `age` (or the
        `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
        `max_age=0` to read the site now.

        Parameters:
          geo (string): TripAdvisor geo_id of the city, region or country (from /search),
            e.g. 187147 for Paris
          page (integer): 1-based page of 30 results (page N holds ranks 30*(N-1)+1 to
            30*N)
          limit (integer): Rows in one page, 1 to 200 (default 50)
          offset (integer): Rows to skip before the page starts (default 0)
          fields (string): Row fields to keep in a list answer, comma separated (at most
            50). A dot reaches into an object, or into each object of an array (venue.city).
            A name no row has is a 400 that lists the fields a row has
          cursor (string): pagination.next_cursor of the previous page, sent with the same
            other params: the next page of the same stored copy of the list, so a walk never
            skips or repeats a row when the cache refreshes or the site reorders. A cursor
            for other params is 400 invalid_cursor; a copy that is gone is 410
            cursor_expired (start again without cursor)
          max_age (integer): Serve a stored answer only when it was read at most this many
            seconds ago (0 to 86400); older, the site is read again. Without it a stored
            answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
            refresh=true. Any other value is 400 invalid_max_age
        """
        return self._get("/hotels", {"geo": geo, "page": page, "limit": limit, "offset": offset, "fields": fields, "cursor": cursor, "max_age": max_age})

    def hotels_all(self, *, geo: Optional[str] = None, limit: Optional[int] = None, offset: Optional[int] = None, fields: Optional[str] = None, cursor: Optional[str] = None, max_age: Optional[int] = None) -> Dict[str, Any]:
        """
        Up to the first 1000 hotels of a location in one call, in traveler-ranked order.

        Same rows as /hotels, sponsored placements left out. The location's total hotel
        count is returned too and may exceed the rows returned.

        Each successful request uses 5 credits.

        An answer is kept up to 6 hours and given again to the same request; `age` (or the
        `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
        `max_age=0` to read the site now.

        Parameters:
          geo (string): TripAdvisor geo_id of the city, region or country (from /search),
            e.g. 187147 for Paris
          limit (integer): Rows in one page, 1 to 1000 (default 100)
          offset (integer): Rows to skip before the page starts (default 0)
          fields (string): Row fields to keep in a list answer, comma separated (at most
            50). A dot reaches into an object, or into each object of an array (venue.city).
            A name no row has is a 400 that lists the fields a row has
          cursor (string): pagination.next_cursor of the previous page, sent with the same
            other params: the next page of the same stored copy of the list, so a walk never
            skips or repeats a row when the cache refreshes or the site reorders. A cursor
            for other params is 400 invalid_cursor; a copy that is gone is 410
            cursor_expired (start again without cursor)
          max_age (integer): Serve a stored answer only when it was read at most this many
            seconds ago (0 to 86400); older, the site is read again. Without it a stored
            answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
            refresh=true. Any other value is 400 invalid_max_age
        """
        return self._get("/hotels-all", {"geo": geo, "limit": limit, "offset": offset, "fields": fields, "cursor": cursor, "max_age": max_age})

    def photos(self, *, id: Optional[str] = None, limit: Optional[int] = None, offset: Optional[int] = None, fields: Optional[str] = None, cursor: Optional[str] = None, max_age: Optional[int] = None) -> Dict[str, Any]:
        """
        The first 100 photos of one place (hotel, restaurant or attraction) in gallery
        order.

        Also returns the place's total photo count. Each photo says who supplied it
        (TRAVELER, OWNER, MANAGEMENT, ...).

        Each successful request uses 5 credits.

        An answer is kept up to 6 hours and given again to the same request; `age` (or the
        `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
        `max_age=0` to read the site now.

        Parameters:
          id (string): TripAdvisor place id (the id the list endpoints return, the d<id>
            in a place URL), e.g. 294555
          limit (integer): Rows in one page, 1 to 30 (default 10)
          offset (integer): Rows to skip before the page starts (default 0)
          fields (string): Row fields to keep in a list answer, comma separated (at most
            50). A dot reaches into an object, or into each object of an array (venue.city).
            A name no row has is a 400 that lists the fields a row has
          cursor (string): pagination.next_cursor of the previous page, sent with the same
            other params: the next page of the same stored copy of the list, so a walk never
            skips or repeats a row when the cache refreshes or the site reorders. A cursor
            for other params is 400 invalid_cursor; a copy that is gone is 410
            cursor_expired (start again without cursor)
          max_age (integer): Serve a stored answer only when it was read at most this many
            seconds ago (0 to 86400); older, the site is read again. Without it a stored
            answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
            refresh=true. Any other value is 400 invalid_max_age
        """
        return self._get("/photos", {"id": id, "limit": limit, "offset": offset, "fields": fields, "cursor": cursor, "max_age": max_age})

    def photos_gallery(self, *, id: Optional[str] = None, max_age: Optional[int] = None) -> Dict[str, Any]:
        """
        The photo gallery of one place (hotel, restaurant or attraction), up to 100 photos
        in gallery order.

        Also returns the place's total photo count. Each photo says who supplied it
        (TRAVELER, OWNER, MANAGEMENT, ...).

        Each successful request uses 5 credits.

        An answer is kept up to 6 hours and given again to the same request; `age` (or the
        `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
        `max_age=0` to read the site now.

        Parameters:
          id (string): TripAdvisor place id (the id the list endpoints return, the d<id>
            in a place URL), e.g. 250927
          max_age (integer): Serve a stored answer only when it was read at most this many
            seconds ago (0 to 86400); older, the site is read again. Without it a stored
            answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
            refresh=true. Any other value is 400 invalid_max_age
        """
        return self._get("/photos-gallery", {"id": id, "max_age": max_age})

    def place(self, *, id: Optional[str] = None, geo: Optional[str] = None, type: Optional[str] = None, max_age: Optional[int] = None) -> Dict[str, Any]:
        """
        Full detail for one place (hotel, restaurant or attraction), for any place id.

        Amenities are given for hotels and cuisines for restaurants.

        Each successful request uses 5 credits.

        An answer is kept up to 6 hours and given again to the same request; `age` (or the
        `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
        `max_age=0` to read the site now.

        Parameters:
          id (string): TripAdvisor place id (the id field of a list row, the d<id> in a
            place URL), e.g. 250927
          geo (string): geo_id of the city the place belongs to (the geo_id of a list
            row), e.g. 187147; used to locate the place's list row when its own page does
            not say
          type (string): hotel, restaurant or attraction; the place's real type wins when
            they differ. One of: hotel, restaurant, attraction
          max_age (integer): Serve a stored answer only when it was read at most this many
            seconds ago (0 to 86400); older, the site is read again. Without it a stored
            answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
            refresh=true. Any other value is 400 invalid_max_age
        """
        return self._get("/place", {"id": id, "geo": geo, "type": type, "max_age": max_age})

    def places_batch(self, *, ids: Optional[str] = None, photos: Optional[int] = None, limit: Optional[int] = None, offset: Optional[int] = None, fields: Optional[str] = None, cursor: Optional[str] = None, max_age: Optional[int] = None) -> Dict[str, Any]:
        """
        Full detail for up to 50 places in one call, one record per id in the order given.

        An id that fails gives {id, error:{code, message}} instead of a record (codes:
        invalid_id, not_found, not_a_place, upstream_error).

        Each successful request uses 5 credits.

        An answer is kept up to 6 hours and given again to the same request; `age` (or the
        `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
        `max_age=0` to read the site now.

        Parameters:
          ids (string): comma list of up to 50 TripAdvisor place ids (hotels, restaurants
            or attractions from any list endpoint)
          photos (integer): photos per place, 0 to 20 (0 leaves them out)
          limit (integer): Rows in one page, 1 to 50 (default 50)
          offset (integer): Rows to skip before the page starts (default 0)
          fields (string): Row fields to keep in a list answer, comma separated (at most
            50). A dot reaches into an object, or into each object of an array (venue.city).
            A name no row has is a 400 that lists the fields a row has
          cursor (string): pagination.next_cursor of the previous page, sent with the same
            other params: the next page of the same stored copy of the list, so a walk never
            skips or repeats a row when the cache refreshes or the site reorders. A cursor
            for other params is 400 invalid_cursor; a copy that is gone is 410
            cursor_expired (start again without cursor)
          max_age (integer): Serve a stored answer only when it was read at most this many
            seconds ago (0 to 86400); older, the site is read again. Without it a stored
            answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
            refresh=true. Any other value is 400 invalid_max_age
        """
        return self._get("/places-batch", {"ids": ids, "photos": photos, "limit": limit, "offset": offset, "fields": fields, "cursor": cursor, "max_age": max_age})

    def places_batch_sourced(self, *, ids: Optional[str] = None, photos: Optional[int] = None, max_age: Optional[int] = None) -> Dict[str, Any]:
        """
        Full detail for up to 50 places in one call, like /places-batch, with where each
        place's coordinates came from.

        coordinates.source is place_page (the place's own page) or city_centre (the centre
        of its city, for tours and places the site never pinned). coordinates.precise is
        true only for place_page.

        Each successful request uses 5 credits.

        An answer is kept up to 6 hours and given again to the same request; `age` (or the
        `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
        `max_age=0` to read the site now.

        Parameters:
          ids (string): comma list of up to 50 TripAdvisor place ids (hotels, restaurants
            or attractions from any list endpoint)
          photos (integer): photos per place, 0 to 20 (0 leaves them out)
          max_age (integer): Serve a stored answer only when it was read at most this many
            seconds ago (0 to 86400); older, the site is read again. Without it a stored
            answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
            refresh=true. Any other value is 400 invalid_max_age
        """
        return self._get("/places-batch-sourced", {"ids": ids, "photos": photos, "max_age": max_age})

    def places_in_area(self, *, north: Optional[float] = None, south: Optional[float] = None, east: Optional[float] = None, west: Optional[float] = None, type: Optional[str] = None, limit: Optional[int] = None, offset: Optional[int] = None, fields: Optional[str] = None, cursor: Optional[str] = None, max_age: Optional[int] = None) -> Dict[str, Any]:
        """
        Attractions, restaurants or hotels inside a map box, in the site's order.

        Returns up to 750 attractions or restaurants and up to 100 hotels. Also returns how
        many places the box holds and whether the site capped that count (750 for
        attractions and restaurants): zoom in for the rest.

        Each successful request uses 5 credits.

        An answer is kept up to 6 hours and given again to the same request; `age` (or the
        `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
        `max_age=0` to read the site now.

        Parameters:
          north (number): northern edge, latitude in decimal degrees (-90 to 90, above
            south)
          south (number): southern edge, latitude in decimal degrees (-90 to 90)
          east (number): eastern edge, longitude in decimal degrees (-180 to 180, above
            west; split a box that crosses the 180th meridian)
          west (number): western edge, longitude in decimal degrees (-180 to 180)
          type (string): attractions, restaurants or hotels. One of: attractions,
            restaurants, hotels
          limit (integer): Rows in one page, 1 to 100 (default 50)
          offset (integer): Rows to skip before the page starts (default 0)
          fields (string): Row fields to keep in a list answer, comma separated (at most
            50). A dot reaches into an object, or into each object of an array (venue.city).
            A name no row has is a 400 that lists the fields a row has
          cursor (string): pagination.next_cursor of the previous page, sent with the same
            other params: the next page of the same stored copy of the list, so a walk never
            skips or repeats a row when the cache refreshes or the site reorders. A cursor
            for other params is 400 invalid_cursor; a copy that is gone is 410
            cursor_expired (start again without cursor)
          max_age (integer): Serve a stored answer only when it was read at most this many
            seconds ago (0 to 86400); older, the site is read again. Without it a stored
            answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
            refresh=true. Any other value is 400 invalid_max_age
        """
        return self._get("/places-in-area", {"north": north, "south": south, "east": east, "west": west, "type": type, "limit": limit, "offset": offset, "fields": fields, "cursor": cursor, "max_age": max_age})

    def restaurants(self, *, geo: Optional[str] = None, page: Optional[int] = None, limit: Optional[int] = None, offset: Optional[int] = None, fields: Optional[str] = None, cursor: Optional[str] = None, max_age: Optional[int] = None) -> Dict[str, Any]:
        """
        Restaurants in a location, 30 per page in highest-rated order.

        Also returns the total number of restaurants the location lists.

        Each successful request uses 5 credits.

        An answer is kept up to 6 hours and given again to the same request; `age` (or the
        `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
        `max_age=0` to read the site now.

        Parameters:
          geo (string): TripAdvisor geo_id of a city (from /search), e.g. 187147 for Paris
          page (integer): 1-based page of 30 results (page N holds ranks 30*(N-1)+1 to
            30*N)
          limit (integer): Rows in one page, 1 to 200 (default 50)
          offset (integer): Rows to skip before the page starts (default 0)
          fields (string): Row fields to keep in a list answer, comma separated (at most
            50). A dot reaches into an object, or into each object of an array (venue.city).
            A name no row has is a 400 that lists the fields a row has
          cursor (string): pagination.next_cursor of the previous page, sent with the same
            other params: the next page of the same stored copy of the list, so a walk never
            skips or repeats a row when the cache refreshes or the site reorders. A cursor
            for other params is 400 invalid_cursor; a copy that is gone is 410
            cursor_expired (start again without cursor)
          max_age (integer): Serve a stored answer only when it was read at most this many
            seconds ago (0 to 86400); older, the site is read again. Without it a stored
            answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
            refresh=true. Any other value is 400 invalid_max_age
        """
        return self._get("/restaurants", {"geo": geo, "page": page, "limit": limit, "offset": offset, "fields": fields, "cursor": cursor, "max_age": max_age})

    def restaurants_filtered(self, *, geo: Optional[str] = None, page: Optional[int] = None, cuisine: Optional[str] = None, price: Optional[str] = None, max_age: Optional[int] = None) -> Dict[str, Any]:
        """
        Restaurants in a location, 30 per page in highest-rated order, optionally filtered
        by cuisine and price range.

        Opening hours come per day (mon..sun) as lists of {open, close} slots in HH:MM,
        empty when closed. Also returns the total matching count, whether a next page exists
        and the cuisines and price ranges the location offers with their counts.

        Each successful request uses 5 credits.

        An answer is kept up to 6 hours and given again to the same request; `age` (or the
        `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
        `max_age=0` to read the site now.

        Parameters:
          geo (string): TripAdvisor geo_id of a city (from /search), e.g. 293974 for
            Istanbul
          page (integer): 1-based page of 30 (page N returns ranks 30*(N-1)+1 to 30*N)
          cuisine (string): optional cuisine name or id (e.g. Seafood or 10643, Turkish or
            10663, Italian or 4617); comma-separate several to match any of them
          price (string): optional price range: cheap (Cheap Eats), mid (Mid-range) or
            fine (Fine Dining); comma-separate several, e.g. cheap,mid
          max_age (integer): Serve a stored answer only when it was read at most this many
            seconds ago (0 to 86400); older, the site is read again. Without it a stored
            answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
            refresh=true. Any other value is 400 invalid_max_age
        """
        return self._get("/restaurants-filtered", {"geo": geo, "page": page, "cuisine": cuisine, "price": price, "max_age": max_age})

    def reviews(self, *, id: Optional[str] = None, geo: Optional[str] = None, type: Optional[str] = None, page: Optional[int] = None, limit: Optional[int] = None, offset: Optional[int] = None, fields: Optional[str] = None, cursor: Optional[str] = None, max_age: Optional[int] = None) -> Dict[str, Any]:
        """
        Traveler reviews of one place (hotel, restaurant or attraction), newest first, 15
        per page.

        The stay or visit date is given as the last day of the month the site shows.

        Each successful request uses 5 credits.

        An answer is kept up to 6 hours and given again to the same request; `age` (or the
        `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
        `max_age=0` to read the site now.

        Parameters:
          id (string): TripAdvisor place id (the id from a list endpoint, the d<id> in a
            place URL), e.g. 250927
          geo (string): optional geo_id of the place; when given it must be numeric
            (reviews are looked up by id)
          type (string): optional place type (hotel, restaurant or attraction); reviews
            are looked up by id alone
          page (integer): 1-based page of 15 reviews
          limit (integer): Rows in one page, 1 to 200 (default 50)
          offset (integer): Rows to skip before the page starts (default 0)
          fields (string): Row fields to keep in a list answer, comma separated (at most
            50). A dot reaches into an object, or into each object of an array (venue.city).
            A name no row has is a 400 that lists the fields a row has
          cursor (string): pagination.next_cursor of the previous page, sent with the same
            other params: the next page of the same stored copy of the list, so a walk never
            skips or repeats a row when the cache refreshes or the site reorders. A cursor
            for other params is 400 invalid_cursor; a copy that is gone is 410
            cursor_expired (start again without cursor)
          max_age (integer): Serve a stored answer only when it was read at most this many
            seconds ago (0 to 86400); older, the site is read again. Without it a stored
            answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
            refresh=true. Any other value is 400 invalid_max_age
        """
        return self._get("/reviews", {"id": id, "geo": geo, "type": type, "page": page, "limit": limit, "offset": offset, "fields": fields, "cursor": cursor, "max_age": max_age})

    def search(self, *, q: Optional[str] = None, types: Optional[str] = None, limit: Optional[int] = None, offset: Optional[int] = None, fields: Optional[str] = None, cursor: Optional[str] = None, max_age: Optional[int] = None) -> Dict[str, Any]:
        """
        Resolve a place name to its 4 best-matching TripAdvisor geo locations (cities,
        regions, countries), best first: geo_id, name, type, parent, coordinates and URL.

        Each successful request uses 5 credits.

        An answer is kept up to 6 hours and given again to the same request; `age` (or the
        `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
        `max_age=0` to read the site now.

        Parameters:
          q (string): place name to resolve, e.g. a city or country
          types (string): optional comma list of kinds to search instead of geos (geo,
            accommodation, attraction, attraction_product, eatery, airline, ship,
            cruise_line); omit for cities, regions and countries
          limit (integer): Rows in one page, 1 to 200 (default 50)
          offset (integer): Rows to skip before the page starts (default 0)
          fields (string): Row fields to keep in a list answer, comma separated (at most
            50). A dot reaches into an object, or into each object of an array (venue.city).
            A name no row has is a 400 that lists the fields a row has
          cursor (string): pagination.next_cursor of the previous page, sent with the same
            other params: the next page of the same stored copy of the list, so a walk never
            skips or repeats a row when the cache refreshes or the site reorders. A cursor
            for other params is 400 invalid_cursor; a copy that is gone is 410
            cursor_expired (start again without cursor)
          max_age (integer): Serve a stored answer only when it was read at most this many
            seconds ago (0 to 86400); older, the site is read again. Without it a stored
            answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
            refresh=true. Any other value is 400 invalid_max_age
        """
        return self._get("/search", {"q": q, "types": types, "limit": limit, "offset": offset, "fields": fields, "cursor": cursor, "max_age": max_age})

    def search_grouped(self, *, q: Optional[str] = None, lat: Optional[str] = None, lng: Optional[str] = None, types: Optional[str] = None, max_age: Optional[int] = None) -> Dict[str, Any]:
        """
        Resolve a place or venue name to TripAdvisor locations, up to 20 best matches of
        each kind, grouped by kind.

        Kinds come in this order: cities and regions, hotels, attractions, tours,
        restaurants, airlines, cruise ships, cruise lines. Results are deduplicated, can be
        ranked toward a lat/lng point and filtered by kind.

        Each successful request uses 5 credits.

        An answer is kept up to 6 hours and given again to the same request; `age` (or the
        `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
        `max_age=0` to read the site now.

        Parameters:
          q (string): place or venue name, e.g. a city, landmark or hotel
          lat (string): optional latitude to rank results near (give together with lng)
          lng (string): optional longitude to rank results near (give together with lat)
          types (string): optional comma list of kinds to keep: geo, accommodation,
            attraction, attraction_product, eatery, airline, ship, cruise_line (e.g. geo for
            cities and countries only); the filter keeps the ranking of the unfiltered list
          max_age (integer): Serve a stored answer only when it was read at most this many
            seconds ago (0 to 86400); older, the site is read again. Without it a stored
            answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
            refresh=true. Any other value is 400 invalid_max_age
        """
        return self._get("/search-grouped", {"q": q, "lat": lat, "lng": lng, "types": types, "max_age": max_age})

    def search_places(self, *, q: Optional[str] = None, lat: Optional[str] = None, lng: Optional[str] = None, types: Optional[str] = None, max_age: Optional[int] = None) -> Dict[str, Any]:
        """
        Resolve a place or venue name to up to 10 TripAdvisor locations of any kind (cities,
        hotels, attractions, tours, restaurants), optionally ranked toward a lat/lng point.

        Each successful request uses 5 credits.

        An answer is kept up to 6 hours and given again to the same request; `age` (or the
        `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
        `max_age=0` to read the site now.

        Parameters:
          q (string): place or venue name, e.g. a city, landmark or hotel
          lat (string): optional latitude to rank results near (give together with lng)
          lng (string): optional longitude to rank results near (give together with lat)
          types (string): optional comma list of kinds to search (geo, accommodation,
            attraction, attraction_product, eatery, airline, ship, cruise_line); omit for
            every kind
          max_age (integer): Serve a stored answer only when it was read at most this many
            seconds ago (0 to 86400); older, the site is read again. Without it a stored
            answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
            refresh=true. Any other value is 400 invalid_max_age
        """
        return self._get("/search-places", {"q": q, "lat": lat, "lng": lng, "types": types, "max_age": max_age})

    def _get(self, path: str, params: Dict[str, Any]) -> Dict[str, Any]:
        query = {}
        for name, value in params.items():
            if value is None:
                continue
            text = str(value).lower() if isinstance(value, bool) else str(value)
            token = "{" + name + "}"
            if token in path:
                path = path.replace(token, urllib.parse.quote(text, safe=""))
            else:
                query[name] = text
        url = self.base_url + path + ("?" + urllib.parse.urlencode(query) if query else "")
        request = urllib.request.Request(
            url,
            headers={
                "Authorization": "Bearer " + self.api_key,
                "Accept": "application/json",
                "User-Agent": "tripadvisor-unofficial-sdk/0.1.0 (python)",
            },
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                return json.loads(response.read())
        except urllib.error.HTTPError as error:
            body = error.read().decode("utf-8", "replace")
            try:
                detail = json.loads(body)
            except ValueError:
                detail = None
            if not isinstance(detail, dict):
                detail = {}
            raise ApiError(
                error.code,
                str(detail.get("error", "http_error")),
                str(detail.get("message", body[:200])),
            ) from None
