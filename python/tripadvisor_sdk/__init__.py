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

    def attractions(self, *, geo: Optional[str] = None, page: Optional[int] = None, limit: Optional[int] = None, offset: Optional[int] = None, undefined: Optional[str] = None, undefined: Optional[str] = None, undefined: Optional[str] = None) -> Dict[str, Any]:
        """
        Top attractions / things to do in a location, in the site's traveler-favorite order,
        30 per page: rank, id, name, URL, rating, review count, category, price teaser,
        description, coordinates and image, plus the location's geo_id.

        Each successful request uses 5 credits.

        Parameters:
          geo (string): TripAdvisor geo_id of the city, region or country (from /search),
            e.g. 187147 for Paris
          page (integer): 1-based page of 30 results (page N holds ranks 30*(N-1)+1 to
            30*N)
          limit (integer): Rows in one page, 1 to 200 (default 50)
          offset (integer): Rows to skip before the page starts (default 0)
          undefined (string)
          undefined (string)
          undefined (string)
        """
        return self._get("/attractions", {"geo": geo, "page": page, "limit": limit, "offset": offset, undefined: undefined, undefined: undefined, undefined: undefined})

    def attractions_v2(self, *, geo: Optional[str] = None, page: Optional[int] = None, category: Optional[str] = None, limit: Optional[int] = None, offset: Optional[int] = None, undefined: Optional[str] = None, undefined: Optional[str] = None, undefined: Optional[str] = None) -> Dict[str, Any]:
        """
        Reviewed attractions in a location, in the site's traveler-favorite order,
        optionally limited to one category; each page covers 30 site ranks, and attractions
        that have no reviews yet are left out (so a page can hold fewer than 30). Each row
        has rank, id, name, URL, rating, review count, type string, price teaser,
        description, coordinates, image, top-level categories, type tags (id/name) and
        neighborhood. Also returns the total count, whether a next page exists and the
        categories the location offers with their counts.

        Each successful request uses 5 credits.

        Parameters:
          geo (string): TripAdvisor geo_id of the city, region or country (from /search),
            e.g. 293974 for Istanbul
          page (integer): 1-based page of 30 site ranks (page N covers ranks 30*(N-1)+1 to
            30*N)
          category (string): optional category id: 47 Sights & Landmarks, 49 Museums, 57
            Nature & Parks, 56 Fun & Games, 20 Nightlife, 40 Spas & Wellness, 41 Classes &
            Workshops, 48 Zoos & Aquariums, 52 Water & Amusement Parks, 53 Casinos &
            Gambling, 55 Boat Tours & Water Sports
          limit (integer): Rows in one page, 1 to 200 (default 50)
          offset (integer): Rows to skip before the page starts (default 0)
          undefined (string)
          undefined (string)
          undefined (string)
        """
        return self._get("/attractions-v2", {"geo": geo, "page": page, "category": category, "limit": limit, "offset": offset, undefined: undefined, undefined: undefined, undefined: undefined})

    def explore(self, *, q: Optional[str] = None, kind: Optional[str] = None, reviews: Optional[int] = None, page: Optional[int] = None, limit: Optional[int] = None, offset: Optional[int] = None, undefined: Optional[str] = None, undefined: Optional[str] = None, undefined: Optional[str] = None) -> Dict[str, Any]:
        """
        Trip planner in one call: a place name (or geo_id) is resolved to its TripAdvisor
        location, then its attractions, hotels or restaurants are listed 30 per page in the
        site's order (the rows of /attractions-v2, /hotels or /restaurants-v2 plus type and
        geo_id), optionally with the newest 15 reviews attached to the top N rows. An
        ambiguous or unknown name answers 400 with the candidate places.

        Each successful request uses 5 credits.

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
          undefined (string)
          undefined (string)
          undefined (string)
        """
        return self._get("/explore", {"q": q, "kind": kind, "reviews": reviews, "page": page, "limit": limit, "offset": offset, undefined: undefined, undefined: undefined, undefined: undefined})

    def geo(self, *, geo: Optional[str] = None, ids: Optional[str] = None, undefined: Optional[str] = None) -> Dict[str, Any]:
        """
        One TripAdvisor geo location (city, municipality, district, province, region,
        country, continent) with its full chain of parent locations, nearest first, as the
        site's own hierarchy has it (the breadcrumb of its Tourism page, e.g. Muratpasa >
        Antalya > Antalya Province > Turkish Mediterranean Coast > Türkiye > Europe). Each
        record: geo_id, name, type (the site's place type: CITY, MUNICIPALITY, PROVINCE,
        REGION, COUNTRY, CONTINENT ...), coordinates {latitude, longitude} (null where the
        site gives none), url, parent_geo_id, ancestors[] (each with geo_id, name, type,
        coordinates, url; from the nearest parent up to the continent, "World" left out) and
        ancestors_complete (false if the chain could not be followed all the way up). With
        `ids`, returns {"results": [...]}, one record per id in the order given; an id that
        fails comes back as {"geo_id", "error"}.

        Each successful request uses 5 credits.

        Parameters:
          geo (string): TripAdvisor geo_id of the location, e.g. 15300585 (Muratpasa),
            297962 (Antalya), 293969 (Türkiye)
          ids (string): comma-separated list of up to 20 geo_ids; when given, overrides
            `geo` and returns one record per id
          undefined (string)
        """
        return self._get("/geo", {"geo": geo, "ids": ids, undefined: undefined})

    def hotel_offers(self, *, geo: Optional[str] = None, checkInDate: Optional[str] = None, checkOutDate: Optional[str] = None, adults: Optional[int] = None, rooms: Optional[int] = None, childrenAges: Optional[str] = None, limit: Optional[int] = None, offset: Optional[int] = None, undefined: Optional[str] = None, undefined: Optional[str] = None, undefined: Optional[str] = None) -> Dict[str, Any]:
        """
        Live hotel price offers for a location and stay, the first 30 hotels in the site's
        traveler-ranked order: id, name, URL, rating, review count, lowest partner offer and
        the featured partner's offer (nightly, in USD, as the site shows them), award, image
        and neighborhood.

        Each successful request uses 5 credits.

        Parameters:
          geo (string): TripAdvisor geo_id (from /search), e.g. 187147 for Paris
          checkInDate (string): check-in date, YYYY-MM-DD (default: 30 days from today)
          checkOutDate (string): check-out date, YYYY-MM-DD (default: check-in + 2 nights)
          adults (integer): number of adults
          rooms (integer): number of rooms
          childrenAges (string): comma-separated children ages, e.g. 4,9
          limit (integer): Rows in one page, 1 to 200 (default 50)
          offset (integer): Rows to skip before the page starts (default 0)
          undefined (string)
          undefined (string)
          undefined (string)
        """
        return self._get("/hotel-offers", {"geo": geo, "checkInDate": checkInDate, "checkOutDate": checkOutDate, "adults": adults, "rooms": rooms, "childrenAges": childrenAges, "limit": limit, "offset": offset, undefined: undefined, undefined: undefined, undefined: undefined})

    def hotel_offers_all(self, *, hotel_id: Optional[str] = None, checkin: Optional[str] = None, checkout: Optional[str] = None, adults: Optional[int] = None, rooms: Optional[int] = None, currency: Optional[str] = None, undefined: Optional[str] = None) -> Dict[str, Any]:
        """
        Every booking-site offer Tripadvisor lists for one hotel and stay (the hotel page's
        full "View all deals" list), cheapest first. Returns the hotel's id, name, latitude,
        longitude and URL, the stay, whether partners had finished answering, the partners
        with no availability, and offers[]: partner (booking site name, e.g. Booking.com,
        Agoda.com, Hotels.com, or "Official Site"), partner_code, price_total (whole stay
        incl. taxes and fees the site knows), price_nightly (price_total / nights),
        currency, taxes_included, free_cancellation (true when the partner shows it, else
        null), free_cancellation_text, no_prepayment, is_lowest, is_official_site,
        is_member_rate, rooms_remaining, url (the link that opens this hotel on the
        partner's site for these dates and guests) and url_type ("tripadvisor_clickout":
        Tripadvisor's redirect link to the partner's property page; the partner's own URL is
        not handed out without a browser click). Partners shown can vary with the visitor's
        country.

        Each successful request uses 5 credits.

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
          undefined (string)
        """
        return self._get("/hotel-offers-all", {"hotel_id": hotel_id, "checkin": checkin, "checkout": checkout, "adults": adults, "rooms": rooms, "currency": currency, undefined: undefined})

    def hotel_offers_v2(self, *, geo: Optional[str] = None, checkInDate: Optional[str] = None, checkOutDate: Optional[str] = None, adults: Optional[int] = None, rooms: Optional[int] = None, childrenAges: Optional[str] = None, currency: Optional[str] = None, sort: Optional[str] = None, limit: Optional[int] = None, offset: Optional[int] = None, undefined: Optional[str] = None, undefined: Optional[str] = None, undefined: Optional[str] = None) -> Dict[str, Any]:
        """
        Live, dated hotel offers for a location: every hotel the location lists, in the
        chosen order (sponsored placements left out), each with rank, id, name, URL, rating,
        review count, lowest partner offer and featured partner offer (nightly price incl.
        mandatory fees, formatted in the requested currency; null when no partner has
        availability), award, image and neighborhood. Also returns the site's hotel count
        for the location and whether partner offers had finished loading.

        Each successful request uses 5 credits.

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
          limit (integer): Rows in one page, 1 to 100 (default 30)
          offset (integer): Rows to skip before the page starts (default 0)
          undefined (string)
          undefined (string)
          undefined (string)
        """
        return self._get("/hotel-offers-v2", {"geo": geo, "checkInDate": checkInDate, "checkOutDate": checkOutDate, "adults": adults, "rooms": rooms, "childrenAges": childrenAges, "currency": currency, "sort": sort, "limit": limit, "offset": offset, undefined: undefined, undefined: undefined, undefined: undefined})

    def hotels(self, *, geo: Optional[str] = None, page: Optional[int] = None, limit: Optional[int] = None, offset: Optional[int] = None, undefined: Optional[str] = None, undefined: Optional[str] = None, undefined: Optional[str] = None) -> Dict[str, Any]:
        """
        Hotels and other lodging in a location, 30 per page in the site's traveler-ranked
        order (sponsored placements left out): rank, id, name, URL, rating, review count,
        typical undated USD nightly price band, category ranking, accommodation type, phone,
        address, coordinates, neighborhood, highlighted amenities, award and image. Also
        returns the total number of hotels the location holds.

        Each successful request uses 5 credits.

        Parameters:
          geo (string): TripAdvisor geo_id of the city, region or country (from /search),
            e.g. 187147 for Paris
          page (integer): 1-based page of 30 results (page N holds ranks 30*(N-1)+1 to
            30*N)
          limit (integer): Rows in one page, 1 to 200 (default 50)
          offset (integer): Rows to skip before the page starts (default 0)
          undefined (string)
          undefined (string)
          undefined (string)
        """
        return self._get("/hotels", {"geo": geo, "page": page, "limit": limit, "offset": offset, undefined: undefined, undefined: undefined, undefined: undefined})

    def hotels_all(self, *, geo: Optional[str] = None, limit: Optional[int] = None, offset: Optional[int] = None, undefined: Optional[str] = None, undefined: Optional[str] = None, undefined: Optional[str] = None) -> Dict[str, Any]:
        """
        Up to the first 1000 hotels of a location in one call, in the site's traveler-ranked
        order (sponsored placements left out), with the same fields as /hotels, plus the
        location's total hotel count (which may exceed what is returned).

        Each successful request uses 5 credits.

        Parameters:
          geo (string): TripAdvisor geo_id of the city, region or country (from /search),
            e.g. 187147 for Paris
          limit (integer): Rows in one page, 1 to 1000 (default 100)
          offset (integer): Rows to skip before the page starts (default 0)
          undefined (string)
          undefined (string)
          undefined (string)
        """
        return self._get("/hotels-all", {"geo": geo, "limit": limit, "offset": offset, undefined: undefined, undefined: undefined, undefined: undefined})

    def photos(self, *, id: Optional[str] = None, limit: Optional[int] = None, offset: Optional[int] = None, undefined: Optional[str] = None, undefined: Optional[str] = None, undefined: Optional[str] = None) -> Dict[str, Any]:
        """
        The first 100 photos of one place (hotel, restaurant or attraction) in the site's
        gallery order, with the place's total photo count: photo id, largest rendition URL
        and size, caption, author, author profile, who supplied it (TRAVELER, OWNER,
        MANAGEMENT, ...) and upload time.

        Each successful request uses 5 credits.

        Parameters:
          id (string): TripAdvisor place id (the id the list endpoints return, the d<id>
            in a place URL), e.g. 294555
          limit (integer): Rows in one page, 1 to 30 (default 10)
          offset (integer): Rows to skip before the page starts (default 0)
          undefined (string)
          undefined (string)
          undefined (string)
        """
        return self._get("/photos", {"id": id, "limit": limit, "offset": offset, undefined: undefined, undefined: undefined, undefined: undefined})

    def photos_v2(self, *, id: Optional[str] = None, limit: Optional[int] = None, offset: Optional[int] = None, undefined: Optional[str] = None, undefined: Optional[str] = None, undefined: Optional[str] = None) -> Dict[str, Any]:
        """
        The photo gallery of one place (hotel, restaurant or attraction), up to 100 photos
        in the site's gallery order, with the place's total photo count: photo id, largest
        rendition URL and size, caption, author, author profile, who supplied it (TRAVELER,
        OWNER, MANAGEMENT, ...) and upload time.

        Each successful request uses 5 credits.

        Parameters:
          id (string): TripAdvisor place id (the id the list endpoints return, the d<id>
            in a place URL), e.g. 250927
          limit (integer): Rows in one page, 1 to 100 (default 100)
          offset (integer): Rows to skip before the page starts (default 0)
          undefined (string)
          undefined (string)
          undefined (string)
        """
        return self._get("/photos-v2", {"id": id, "limit": limit, "offset": offset, undefined: undefined, undefined: undefined, undefined: undefined})

    def place(self, *, id: Optional[str] = None, geo: Optional[str] = None, type: Optional[str] = None, undefined: Optional[str] = None) -> Dict[str, Any]:
        """
        Full detail for one place (hotel, restaurant or attraction): name, rating, review
        count, ranking in its city, price level, description, photo count, phone, address,
        coordinates, image, URL, plus amenities (hotels), cuisines (restaurants), opening
        hours and category. Works for any place id.

        Each successful request uses 5 credits.

        Parameters:
          id (string): TripAdvisor place id (the id field of a list row, the d<id> in a
            place URL), e.g. 250927
          geo (string): geo_id of the city the place belongs to (the geo_id of a list
            row), e.g. 187147; used to locate the place's list row when its own page does
            not say
          type (string): hotel, restaurant or attraction; the place's real type wins when
            they differ. One of: hotel, restaurant, attraction
          undefined (string)
        """
        return self._get("/place", {"id": id, "geo": geo, "type": type, undefined: undefined})

    def places_batch(self, *, ids: Optional[str] = None, photos: Optional[int] = None, limit: Optional[int] = None, offset: Optional[int] = None, undefined: Optional[str] = None, undefined: Optional[str] = None, undefined: Optional[str] = None) -> Dict[str, Any]:
        """
        Full detail for up to 50 places in one call, one record per id in the order given:
        type, name, geo_id, rating, review count, ranking, price level, description, photo
        count, phone, website, address, coordinates, image, URL, categories, cuisines,
        opening hours, category and the first photos. An id that fails gives {id,
        error:{code, message}} instead (codes: invalid_id, not_found, not_a_place,
        upstream_error).

        Each successful request uses 5 credits.

        Parameters:
          ids (string): comma list of up to 50 TripAdvisor place ids (hotels, restaurants
            or attractions from any list endpoint)
          photos (integer): photos per place, 0 to 20 (0 leaves them out)
          limit (integer): Rows in one page, 1 to 50 (default 50)
          offset (integer): Rows to skip before the page starts (default 0)
          undefined (string)
          undefined (string)
          undefined (string)
        """
        return self._get("/places-batch", {"ids": ids, "photos": photos, "limit": limit, "offset": offset, undefined: undefined, undefined: undefined, undefined: undefined})

    def places_batch_v2(self, *, ids: Optional[str] = None, photos: Optional[int] = None, limit: Optional[int] = None, offset: Optional[int] = None, undefined: Optional[str] = None, undefined: Optional[str] = None, undefined: Optional[str] = None) -> Dict[str, Any]:
        """
        Same as /places-batch, plus where each place's coordinates came from:
        coordinates.source is place_page (the place's own page) or city_centre (the centre
        of its city, for tours and places the site never pinned), and coordinates.precise is
        true only for place_page.

        Each successful request uses 5 credits.

        Parameters:
          ids (string): comma list of up to 50 TripAdvisor place ids (hotels, restaurants
            or attractions from any list endpoint)
          photos (integer): photos per place, 0 to 20 (0 leaves them out)
          limit (integer): Rows in one page, 1 to 50 (default 50)
          offset (integer): Rows to skip before the page starts (default 0)
          undefined (string)
          undefined (string)
          undefined (string)
        """
        return self._get("/places-batch-v2", {"ids": ids, "photos": photos, "limit": limit, "offset": offset, undefined: undefined, undefined: undefined, undefined: undefined})

    def places_in_area(self, *, north: Optional[float] = None, south: Optional[float] = None, east: Optional[float] = None, west: Optional[float] = None, type: Optional[str] = None, limit: Optional[int] = None, offset: Optional[int] = None, undefined: Optional[str] = None, undefined: Optional[str] = None, undefined: Optional[str] = None) -> Dict[str, Any]:
        """
        Places inside a map box, in the site's order (up to 750 attractions or restaurants,
        up to 100 hotels): attractions, restaurants or hotels, each with id, name, geo_id,
        URL, coordinates, rating, review count, categories and award; restaurants and hotels
        also carry ranking, price level, phone, address and a thumbnail, restaurants their
        website and opening hours. Also returns how many places the box holds and whether
        the site capped that count (750 for attractions and restaurants: zoom in for the
        rest).

        Each successful request uses 5 credits.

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
          undefined (string)
          undefined (string)
          undefined (string)
        """
        return self._get("/places-in-area", {"north": north, "south": south, "east": east, "west": west, "type": type, "limit": limit, "offset": offset, undefined: undefined, undefined: undefined, undefined: undefined})

    def restaurants(self, *, geo: Optional[str] = None, page: Optional[int] = None, limit: Optional[int] = None, offset: Optional[int] = None, undefined: Optional[str] = None, undefined: Optional[str] = None, undefined: Optional[str] = None) -> Dict[str, Any]:
        """
        Restaurants in a location, 30 per page in the site's highest-rated order: rank, id,
        name, URL, rating, review count, price range, cuisines, phone, address, coordinates,
        image and whether it takes reservations. Also returns the total number of
        restaurants the location lists.

        Each successful request uses 5 credits.

        Parameters:
          geo (string): TripAdvisor geo_id of a city (from /search), e.g. 187147 for Paris
          page (integer): 1-based page of 30 results (page N holds ranks 30*(N-1)+1 to
            30*N)
          limit (integer): Rows in one page, 1 to 200 (default 50)
          offset (integer): Rows to skip before the page starts (default 0)
          undefined (string)
          undefined (string)
          undefined (string)
        """
        return self._get("/restaurants", {"geo": geo, "page": page, "limit": limit, "offset": offset, undefined: undefined, undefined: undefined, undefined: undefined})

    def restaurants_v2(self, *, geo: Optional[str] = None, page: Optional[int] = None, cuisine: Optional[str] = None, price: Optional[str] = None, limit: Optional[int] = None, offset: Optional[int] = None, undefined: Optional[str] = None, undefined: Optional[str] = None, undefined: Optional[str] = None) -> Dict[str, Any]:
        """
        Restaurants in a location, 30 per page in the site's highest-rated order, optionally
        filtered by cuisine and price range. Each row has rank, id, name, URL, rating,
        review count, price range, cuisines, phone, address, coordinates, image,
        reservations flag and opening hours per day (mon..sun, each a list of {open, close}
        slots as HH:MM, empty when closed). Also returns the total matching count, whether a
        next page exists and the cuisines and price ranges the location offers with their
        counts.

        Each successful request uses 5 credits.

        Parameters:
          geo (string): TripAdvisor geo_id of a city (from /search), e.g. 293974 for
            Istanbul
          page (integer): 1-based page of 30 (page N returns ranks 30*(N-1)+1 to 30*N)
          cuisine (string): optional cuisine name or id (e.g. Seafood or 10643, Turkish or
            10663, Italian or 4617); comma-separate several to match any of them
          price (string): optional price range: cheap (Cheap Eats), mid (Mid-range) or
            fine (Fine Dining); comma-separate several, e.g. cheap,mid
          limit (integer): Rows in one page, 1 to 200 (default 50)
          offset (integer): Rows to skip before the page starts (default 0)
          undefined (string)
          undefined (string)
          undefined (string)
        """
        return self._get("/restaurants-v2", {"geo": geo, "page": page, "cuisine": cuisine, "price": price, "limit": limit, "offset": offset, undefined: undefined, undefined: undefined, undefined: undefined})

    def reviews(self, *, id: Optional[str] = None, geo: Optional[str] = None, type: Optional[str] = None, page: Optional[int] = None, limit: Optional[int] = None, offset: Optional[int] = None, undefined: Optional[str] = None, undefined: Optional[str] = None, undefined: Optional[str] = None) -> Dict[str, Any]:
        """
        Traveler reviews of one place (hotel, restaurant or attraction), newest first, 15
        per page: id, rating, title, text, published date, stay/visit date (the site gives
        the month; given as its last day), trip type, reviewer name, helpful votes and the
        owner's response.

        Each successful request uses 5 credits.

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
          undefined (string)
          undefined (string)
          undefined (string)
        """
        return self._get("/reviews", {"id": id, "geo": geo, "type": type, "page": page, "limit": limit, "offset": offset, undefined: undefined, undefined: undefined, undefined: undefined})

    def search(self, *, q: Optional[str] = None, types: Optional[str] = None, limit: Optional[int] = None, offset: Optional[int] = None, undefined: Optional[str] = None, undefined: Optional[str] = None, undefined: Optional[str] = None) -> Dict[str, Any]:
        """
        Resolve a place name to its 4 best-matching TripAdvisor geo locations (cities,
        regions, countries), best first: geo_id, name, type, parent, coordinates and URL.

        Each successful request uses 5 credits.

        Parameters:
          q (string): place name to resolve, e.g. a city or country
          types (string): optional comma list of kinds to search instead of geos (geo,
            accommodation, attraction, attraction_product, eatery, airline, ship,
            cruise_line); omit for cities, regions and countries
          limit (integer): Rows in one page, 1 to 200 (default 50)
          offset (integer): Rows to skip before the page starts (default 0)
          undefined (string)
          undefined (string)
          undefined (string)
        """
        return self._get("/search", {"q": q, "types": types, "limit": limit, "offset": offset, undefined: undefined, undefined: undefined, undefined: undefined})

    def search_v2(self, *, q: Optional[str] = None, lat: Optional[str] = None, lng: Optional[str] = None, types: Optional[str] = None, limit: Optional[int] = None, offset: Optional[int] = None, undefined: Optional[str] = None, undefined: Optional[str] = None, undefined: Optional[str] = None) -> Dict[str, Any]:
        """
        Resolve a place or venue name to up to 10 TripAdvisor locations of any kind (cities,
        hotels, attractions, tours, restaurants, ...): id, name, type, parent, coordinates,
        URL and a thumbnail, optionally ranked toward a lat/lng point.

        Each successful request uses 5 credits.

        Parameters:
          q (string): place or venue name, e.g. a city, landmark or hotel
          lat (string): optional latitude to rank results near (give together with lng)
          lng (string): optional longitude to rank results near (give together with lat)
          types (string): optional comma list of kinds to search (geo, accommodation,
            attraction, attraction_product, eatery, airline, ship, cruise_line); omit for
            every kind
          limit (integer): Rows in one page, 1 to 200 (default 50)
          offset (integer): Rows to skip before the page starts (default 0)
          undefined (string)
          undefined (string)
          undefined (string)
        """
        return self._get("/search-v2", {"q": q, "lat": lat, "lng": lng, "types": types, "limit": limit, "offset": offset, undefined: undefined, undefined: undefined, undefined: undefined})

    def search_v3(self, *, q: Optional[str] = None, lat: Optional[str] = None, lng: Optional[str] = None, types: Optional[str] = None, limit: Optional[int] = None, offset: Optional[int] = None, undefined: Optional[str] = None, undefined: Optional[str] = None, undefined: Optional[str] = None) -> Dict[str, Any]:
        """
        Resolve a place or venue name to every TripAdvisor location the site's search
        returns for it, up to 20 best matches of each kind, deduplicated and grouped by kind
        in this order: cities and regions, hotels, attractions, tours, restaurants,
        airlines, cruise ships, cruise lines. Each has id, name, type, parent, coordinates,
        URL and a thumbnail; optionally ranked toward a lat/lng point and filtered by kind.

        Each successful request uses 5 credits.

        Parameters:
          q (string): place or venue name, e.g. a city, landmark or hotel
          lat (string): optional latitude to rank results near (give together with lng)
          lng (string): optional longitude to rank results near (give together with lat)
          types (string): optional comma list of kinds to keep: geo, accommodation,
            attraction, attraction_product, eatery, airline, ship, cruise_line (e.g. geo for
            cities and countries only); the filter keeps the ranking of the unfiltered list
          limit (integer): Rows in one page, 1 to 1000 (default 200)
          offset (integer): Rows to skip before the page starts (default 0)
          undefined (string)
          undefined (string)
          undefined (string)
        """
        return self._get("/search-v3", {"q": q, "lat": lat, "lng": lng, "types": types, "limit": limit, "offset": offset, undefined: undefined, undefined: undefined, undefined: undefined})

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
