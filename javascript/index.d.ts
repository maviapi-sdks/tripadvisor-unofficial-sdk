export declare const DEMO_KEY: string;

export interface ClientOptions {
  /** Your maviapi API key. Default: the MAVIAPI_API_KEY environment variable, then the shared demo key. */
  apiKey?: string;
  baseUrl?: string;
  /** Milliseconds. Default 120000. */
  timeout?: number;
  fetch?: typeof fetch;
}

/** An error status answered by the API. */
export declare class ApiError extends Error {
  status: number;
  code: string;
  constructor(status: number, code: string, message: string);
}

export interface AttractionsParams {
  /**
   * TripAdvisor geo_id of the city, region or country (from /search), e.g. 187147 for
   * Paris
   */
  "geo"?: string;
  /**
   * 1-based page of 30 results (page N holds ranks 30*(N-1)+1 to 30*N)
   */
  "page"?: number;
  /**
   * Rows in one page, 1 to 200 (default 50)
   */
  "limit"?: number;
  /**
   * Rows to skip before the page starts (default 0)
   */
  "offset"?: number;
  undefined?: string;
  undefined?: string;
  undefined?: string;
}

export interface AttractionsV2Params {
  /**
   * TripAdvisor geo_id of the city, region or country (from /search), e.g. 293974 for
   * Istanbul
   */
  "geo"?: string;
  /**
   * 1-based page of 30 site ranks (page N covers ranks 30*(N-1)+1 to 30*N)
   */
  "page"?: number;
  /**
   * optional category id: 47 Sights & Landmarks, 49 Museums, 57 Nature & Parks, 56 Fun &
   * Games, 20 Nightlife, 40 Spas & Wellness, 41 Classes & Workshops, 48 Zoos &
   * Aquariums, 52 Water & Amusement Parks, 53 Casinos & Gambling, 55 Boat Tours & Water
   * Sports
   */
  "category"?: string;
  /**
   * Rows in one page, 1 to 200 (default 50)
   */
  "limit"?: number;
  /**
   * Rows to skip before the page starts (default 0)
   */
  "offset"?: number;
  undefined?: string;
  undefined?: string;
  undefined?: string;
}

export interface ExploreParams {
  /**
   * place name (city, region or country), qualified with its region or country when
   * several places share the name ("Paris, France", "Paris, Texas"), or a numeric
   * geo_id; case and accents are ignored
   */
  "q"?: string;
  /**
   * what to list: attractions, hotels or restaurants. One of: attractions, hotels,
   * restaurants
   */
  "kind"?: string;
  /**
   * attach the first page of reviews (15) to the top N rows of the page, 0 to 5; a
   * failed lookup leaves that row's reviews null
   */
  "reviews"?: number;
  /**
   * 1-based page of 30 (page N holds ranks 30*(N-1)+1 to 30*N); up to 333 for
   * restaurants, 1000 otherwise
   */
  "page"?: number;
  /**
   * Rows in one page, 1 to 200 (default 50)
   */
  "limit"?: number;
  /**
   * Rows to skip before the page starts (default 0)
   */
  "offset"?: number;
  undefined?: string;
  undefined?: string;
  undefined?: string;
}

export interface GeoParams {
  /**
   * TripAdvisor geo_id of the location, e.g. 15300585 (Muratpasa), 297962 (Antalya),
   * 293969 (Türkiye)
   */
  "geo"?: string;
  /**
   * comma-separated list of up to 20 geo_ids; when given, overrides `geo` and returns
   * one record per id
   */
  "ids"?: string;
  undefined?: string;
}

export interface HotelOffersParams {
  /**
   * TripAdvisor geo_id (from /search), e.g. 187147 for Paris
   */
  "geo"?: string;
  /**
   * check-in date, YYYY-MM-DD (default: 30 days from today)
   */
  "checkInDate"?: string;
  /**
   * check-out date, YYYY-MM-DD (default: check-in + 2 nights)
   */
  "checkOutDate"?: string;
  /**
   * number of adults
   */
  "adults"?: number;
  /**
   * number of rooms
   */
  "rooms"?: number;
  /**
   * comma-separated children ages, e.g. 4,9
   */
  "childrenAges"?: string;
  /**
   * Rows in one page, 1 to 200 (default 50)
   */
  "limit"?: number;
  /**
   * Rows to skip before the page starts (default 0)
   */
  "offset"?: number;
  undefined?: string;
  undefined?: string;
  undefined?: string;
}

export interface HotelOffersAllParams {
  /**
   * Tripadvisor location id of the hotel (the d-number in a Hotel_Review URL, or id from
   * /hotels), e.g. 228694
   */
  "hotel_id"?: string;
  /**
   * check-in date, YYYY-MM-DD, today or later (default: 30 days from today)
   */
  "checkin"?: string;
  /**
   * check-out date, YYYY-MM-DD, after checkin, at most 30 nights (default: checkin + 2
   * nights)
   */
  "checkout"?: string;
  /**
   * number of adults (1-16)
   */
  "adults"?: number;
  /**
   * number of rooms (1-8)
   */
  "rooms"?: number;
  /**
   * ISO 4217 currency code for the prices, e.g. USD, EUR, GBP
   */
  "currency"?: string;
  undefined?: string;
}

export interface HotelOffersV2Params {
  /**
   * TripAdvisor geo_id (from /search), e.g. 187147 Paris, 60763 New York City
   */
  "geo"?: string;
  /**
   * check-in date, YYYY-MM-DD, today or later (default: 30 days from today)
   */
  "checkInDate"?: string;
  /**
   * check-out date, YYYY-MM-DD, after checkInDate (default: checkInDate + 2 nights)
   */
  "checkOutDate"?: string;
  /**
   * number of adults (1-16)
   */
  "adults"?: number;
  /**
   * number of rooms (1-8)
   */
  "rooms"?: number;
  /**
   * comma-separated children ages 0-17, e.g. 4,9
   */
  "childrenAges"?: string;
  /**
   * ISO 4217 currency code for the prices, e.g. USD, EUR, GBP, TRY
   */
  "currency"?: string;
  /**
   * POPULARITY (traveler ranked), BEST_VALUE, PRICE_LOW_TO_HIGH or DISTANCE (to the city
   * center). One of: POPULARITY, BEST_VALUE, PRICE_LOW_TO_HIGH, DISTANCE
   */
  "sort"?: string;
  /**
   * Rows in one page, 1 to 100 (default 30)
   */
  "limit"?: number;
  /**
   * Rows to skip before the page starts (default 0)
   */
  "offset"?: number;
  undefined?: string;
  undefined?: string;
  undefined?: string;
}

export interface HotelsParams {
  /**
   * TripAdvisor geo_id of the city, region or country (from /search), e.g. 187147 for
   * Paris
   */
  "geo"?: string;
  /**
   * 1-based page of 30 results (page N holds ranks 30*(N-1)+1 to 30*N)
   */
  "page"?: number;
  /**
   * Rows in one page, 1 to 200 (default 50)
   */
  "limit"?: number;
  /**
   * Rows to skip before the page starts (default 0)
   */
  "offset"?: number;
  undefined?: string;
  undefined?: string;
  undefined?: string;
}

export interface HotelsAllParams {
  /**
   * TripAdvisor geo_id of the city, region or country (from /search), e.g. 187147 for
   * Paris
   */
  "geo"?: string;
  /**
   * Rows in one page, 1 to 1000 (default 100)
   */
  "limit"?: number;
  /**
   * Rows to skip before the page starts (default 0)
   */
  "offset"?: number;
  undefined?: string;
  undefined?: string;
  undefined?: string;
}

export interface PhotosParams {
  /**
   * TripAdvisor place id (the id the list endpoints return, the d<id> in a place URL),
   * e.g. 294555
   */
  "id"?: string;
  /**
   * Rows in one page, 1 to 30 (default 10)
   */
  "limit"?: number;
  /**
   * Rows to skip before the page starts (default 0)
   */
  "offset"?: number;
  undefined?: string;
  undefined?: string;
  undefined?: string;
}

export interface PhotosV2Params {
  /**
   * TripAdvisor place id (the id the list endpoints return, the d<id> in a place URL),
   * e.g. 250927
   */
  "id"?: string;
  /**
   * Rows in one page, 1 to 100 (default 100)
   */
  "limit"?: number;
  /**
   * Rows to skip before the page starts (default 0)
   */
  "offset"?: number;
  undefined?: string;
  undefined?: string;
  undefined?: string;
}

export interface PlaceParams {
  /**
   * TripAdvisor place id (the id field of a list row, the d<id> in a place URL), e.g.
   * 250927
   */
  "id"?: string;
  /**
   * geo_id of the city the place belongs to (the geo_id of a list row), e.g. 187147;
   * used to locate the place's list row when its own page does not say
   */
  "geo"?: string;
  /**
   * hotel, restaurant or attraction; the place's real type wins when they differ. One
   * of: hotel, restaurant, attraction
   */
  "type"?: string;
  undefined?: string;
}

export interface PlacesBatchParams {
  /**
   * comma list of up to 50 TripAdvisor place ids (hotels, restaurants or attractions
   * from any list endpoint)
   */
  "ids"?: string;
  /**
   * photos per place, 0 to 20 (0 leaves them out)
   */
  "photos"?: number;
  /**
   * Rows in one page, 1 to 50 (default 50)
   */
  "limit"?: number;
  /**
   * Rows to skip before the page starts (default 0)
   */
  "offset"?: number;
  undefined?: string;
  undefined?: string;
  undefined?: string;
}

export interface PlacesBatchV2Params {
  /**
   * comma list of up to 50 TripAdvisor place ids (hotels, restaurants or attractions
   * from any list endpoint)
   */
  "ids"?: string;
  /**
   * photos per place, 0 to 20 (0 leaves them out)
   */
  "photos"?: number;
  /**
   * Rows in one page, 1 to 50 (default 50)
   */
  "limit"?: number;
  /**
   * Rows to skip before the page starts (default 0)
   */
  "offset"?: number;
  undefined?: string;
  undefined?: string;
  undefined?: string;
}

export interface PlacesInAreaParams {
  /**
   * northern edge, latitude in decimal degrees (-90 to 90, above south)
   */
  "north"?: number;
  /**
   * southern edge, latitude in decimal degrees (-90 to 90)
   */
  "south"?: number;
  /**
   * eastern edge, longitude in decimal degrees (-180 to 180, above west; split a box
   * that crosses the 180th meridian)
   */
  "east"?: number;
  /**
   * western edge, longitude in decimal degrees (-180 to 180)
   */
  "west"?: number;
  /**
   * attractions, restaurants or hotels. One of: attractions, restaurants, hotels
   */
  "type"?: string;
  /**
   * Rows in one page, 1 to 100 (default 50)
   */
  "limit"?: number;
  /**
   * Rows to skip before the page starts (default 0)
   */
  "offset"?: number;
  undefined?: string;
  undefined?: string;
  undefined?: string;
}

export interface RestaurantsParams {
  /**
   * TripAdvisor geo_id of a city (from /search), e.g. 187147 for Paris
   */
  "geo"?: string;
  /**
   * 1-based page of 30 results (page N holds ranks 30*(N-1)+1 to 30*N)
   */
  "page"?: number;
  /**
   * Rows in one page, 1 to 200 (default 50)
   */
  "limit"?: number;
  /**
   * Rows to skip before the page starts (default 0)
   */
  "offset"?: number;
  undefined?: string;
  undefined?: string;
  undefined?: string;
}

export interface RestaurantsV2Params {
  /**
   * TripAdvisor geo_id of a city (from /search), e.g. 293974 for Istanbul
   */
  "geo"?: string;
  /**
   * 1-based page of 30 (page N returns ranks 30*(N-1)+1 to 30*N)
   */
  "page"?: number;
  /**
   * optional cuisine name or id (e.g. Seafood or 10643, Turkish or 10663, Italian or
   * 4617); comma-separate several to match any of them
   */
  "cuisine"?: string;
  /**
   * optional price range: cheap (Cheap Eats), mid (Mid-range) or fine (Fine Dining);
   * comma-separate several, e.g. cheap,mid
   */
  "price"?: string;
  /**
   * Rows in one page, 1 to 200 (default 50)
   */
  "limit"?: number;
  /**
   * Rows to skip before the page starts (default 0)
   */
  "offset"?: number;
  undefined?: string;
  undefined?: string;
  undefined?: string;
}

export interface ReviewsParams {
  /**
   * TripAdvisor place id (the id from a list endpoint, the d<id> in a place URL), e.g.
   * 250927
   */
  "id"?: string;
  /**
   * optional geo_id of the place; when given it must be numeric (reviews are looked up
   * by id)
   */
  "geo"?: string;
  /**
   * optional place type (hotel, restaurant or attraction); reviews are looked up by id
   * alone
   */
  "type"?: string;
  /**
   * 1-based page of 15 reviews
   */
  "page"?: number;
  /**
   * Rows in one page, 1 to 200 (default 50)
   */
  "limit"?: number;
  /**
   * Rows to skip before the page starts (default 0)
   */
  "offset"?: number;
  undefined?: string;
  undefined?: string;
  undefined?: string;
}

export interface SearchParams {
  /**
   * place name to resolve, e.g. a city or country
   */
  "q"?: string;
  /**
   * optional comma list of kinds to search instead of geos (geo, accommodation,
   * attraction, attraction_product, eatery, airline, ship, cruise_line); omit for
   * cities, regions and countries
   */
  "types"?: string;
  /**
   * Rows in one page, 1 to 200 (default 50)
   */
  "limit"?: number;
  /**
   * Rows to skip before the page starts (default 0)
   */
  "offset"?: number;
  undefined?: string;
  undefined?: string;
  undefined?: string;
}

export interface SearchV2Params {
  /**
   * place or venue name, e.g. a city, landmark or hotel
   */
  "q"?: string;
  /**
   * optional latitude to rank results near (give together with lng)
   */
  "lat"?: string;
  /**
   * optional longitude to rank results near (give together with lat)
   */
  "lng"?: string;
  /**
   * optional comma list of kinds to search (geo, accommodation, attraction,
   * attraction_product, eatery, airline, ship, cruise_line); omit for every kind
   */
  "types"?: string;
  /**
   * Rows in one page, 1 to 200 (default 50)
   */
  "limit"?: number;
  /**
   * Rows to skip before the page starts (default 0)
   */
  "offset"?: number;
  undefined?: string;
  undefined?: string;
  undefined?: string;
}

export interface SearchV3Params {
  /**
   * place or venue name, e.g. a city, landmark or hotel
   */
  "q"?: string;
  /**
   * optional latitude to rank results near (give together with lng)
   */
  "lat"?: string;
  /**
   * optional longitude to rank results near (give together with lat)
   */
  "lng"?: string;
  /**
   * optional comma list of kinds to keep: geo, accommodation, attraction,
   * attraction_product, eatery, airline, ship, cruise_line (e.g. geo for cities and
   * countries only); the filter keeps the ranking of the unfiltered list
   */
  "types"?: string;
  /**
   * Rows in one page, 1 to 1000 (default 200)
   */
  "limit"?: number;
  /**
   * Rows to skip before the page starts (default 0)
   */
  "offset"?: number;
  undefined?: string;
  undefined?: string;
  undefined?: string;
}

export declare class TripadvisorClient {
  constructor(options?: ClientOptions);
  request(path: string, params?: Record<string, unknown>, required?: string[]): Promise<Record<string, any>>;
  /**
   * Top attractions / things to do in a location, in the site's traveler-favorite order,
   * 30 per page: rank, id, name, URL, rating, review count, category, price teaser,
   * description, coordinates and image, plus the location's geo_id.
   *
   * Each successful request uses 5 credits.
   *
   * Parameters:
   *   geo (string): TripAdvisor geo_id of the city, region or country (from /search),
   *     e.g. 187147 for Paris
   *   page (integer): 1-based page of 30 results (page N holds ranks 30*(N-1)+1 to
   *     30*N)
   *   limit (integer): Rows in one page, 1 to 200 (default 50)
   *   offset (integer): Rows to skip before the page starts (default 0)
   *   undefined (string)
   *   undefined (string)
   *   undefined (string)
   */
  attractions(params?: AttractionsParams): Promise<Record<string, any>>;
  /**
   * Reviewed attractions in a location, in the site's traveler-favorite order,
   * optionally limited to one category; each page covers 30 site ranks, and attractions
   * that have no reviews yet are left out (so a page can hold fewer than 30). Each row
   * has rank, id, name, URL, rating, review count, type string, price teaser,
   * description, coordinates, image, top-level categories, type tags (id/name) and
   * neighborhood. Also returns the total count, whether a next page exists and the
   * categories the location offers with their counts.
   *
   * Each successful request uses 5 credits.
   *
   * Parameters:
   *   geo (string): TripAdvisor geo_id of the city, region or country (from /search),
   *     e.g. 293974 for Istanbul
   *   page (integer): 1-based page of 30 site ranks (page N covers ranks 30*(N-1)+1 to
   *     30*N)
   *   category (string): optional category id: 47 Sights & Landmarks, 49 Museums, 57
   *     Nature & Parks, 56 Fun & Games, 20 Nightlife, 40 Spas & Wellness, 41 Classes &
   *     Workshops, 48 Zoos & Aquariums, 52 Water & Amusement Parks, 53 Casinos &
   *     Gambling, 55 Boat Tours & Water Sports
   *   limit (integer): Rows in one page, 1 to 200 (default 50)
   *   offset (integer): Rows to skip before the page starts (default 0)
   *   undefined (string)
   *   undefined (string)
   *   undefined (string)
   */
  attractionsV2(params?: AttractionsV2Params): Promise<Record<string, any>>;
  /**
   * Trip planner in one call: a place name (or geo_id) is resolved to its TripAdvisor
   * location, then its attractions, hotels or restaurants are listed 30 per page in the
   * site's order (the rows of /attractions-v2, /hotels or /restaurants-v2 plus type and
   * geo_id), optionally with the newest 15 reviews attached to the top N rows. An
   * ambiguous or unknown name answers 400 with the candidate places.
   *
   * Each successful request uses 5 credits.
   *
   * Parameters:
   *   q (string): place name (city, region or country), qualified with its region or
   *     country when several places share the name ("Paris, France", "Paris, Texas"), or
   *     a numeric geo_id; case and accents are ignored
   *   kind (string): what to list: attractions, hotels or restaurants. One of:
   *     attractions, hotels, restaurants
   *   reviews (integer): attach the first page of reviews (15) to the top N rows of
   *     the page, 0 to 5; a failed lookup leaves that row's reviews null
   *   page (integer): 1-based page of 30 (page N holds ranks 30*(N-1)+1 to 30*N); up
   *     to 333 for restaurants, 1000 otherwise
   *   limit (integer): Rows in one page, 1 to 200 (default 50)
   *   offset (integer): Rows to skip before the page starts (default 0)
   *   undefined (string)
   *   undefined (string)
   *   undefined (string)
   */
  explore(params?: ExploreParams): Promise<Record<string, any>>;
  /**
   * One TripAdvisor geo location (city, municipality, district, province, region,
   * country, continent) with its full chain of parent locations, nearest first, as the
   * site's own hierarchy has it (the breadcrumb of its Tourism page, e.g. Muratpasa >
   * Antalya > Antalya Province > Turkish Mediterranean Coast > Türkiye > Europe). Each
   * record: geo_id, name, type (the site's place type: CITY, MUNICIPALITY, PROVINCE,
   * REGION, COUNTRY, CONTINENT ...), coordinates {latitude, longitude} (null where the
   * site gives none), url, parent_geo_id, ancestors[] (each with geo_id, name, type,
   * coordinates, url; from the nearest parent up to the continent, "World" left out) and
   * ancestors_complete (false if the chain could not be followed all the way up). With
   * `ids`, returns {"results": [...]}, one record per id in the order given; an id that
   * fails comes back as {"geo_id", "error"}.
   *
   * Each successful request uses 5 credits.
   *
   * Parameters:
   *   geo (string): TripAdvisor geo_id of the location, e.g. 15300585 (Muratpasa),
   *     297962 (Antalya), 293969 (Türkiye)
   *   ids (string): comma-separated list of up to 20 geo_ids; when given, overrides
   *     `geo` and returns one record per id
   *   undefined (string)
   */
  geo(params?: GeoParams): Promise<Record<string, any>>;
  /**
   * Live hotel price offers for a location and stay, the first 30 hotels in the site's
   * traveler-ranked order: id, name, URL, rating, review count, lowest partner offer and
   * the featured partner's offer (nightly, in USD, as the site shows them), award, image
   * and neighborhood.
   *
   * Each successful request uses 5 credits.
   *
   * Parameters:
   *   geo (string): TripAdvisor geo_id (from /search), e.g. 187147 for Paris
   *   checkInDate (string): check-in date, YYYY-MM-DD (default: 30 days from today)
   *   checkOutDate (string): check-out date, YYYY-MM-DD (default: check-in + 2 nights)
   *   adults (integer): number of adults
   *   rooms (integer): number of rooms
   *   childrenAges (string): comma-separated children ages, e.g. 4,9
   *   limit (integer): Rows in one page, 1 to 200 (default 50)
   *   offset (integer): Rows to skip before the page starts (default 0)
   *   undefined (string)
   *   undefined (string)
   *   undefined (string)
   */
  hotelOffers(params?: HotelOffersParams): Promise<Record<string, any>>;
  /**
   * Every booking-site offer Tripadvisor lists for one hotel and stay (the hotel page's
   * full "View all deals" list), cheapest first. Returns the hotel's id, name, latitude,
   * longitude and URL, the stay, whether partners had finished answering, the partners
   * with no availability, and offers[]: partner (booking site name, e.g. Booking.com,
   * Agoda.com, Hotels.com, or "Official Site"), partner_code, price_total (whole stay
   * incl. taxes and fees the site knows), price_nightly (price_total / nights),
   * currency, taxes_included, free_cancellation (true when the partner shows it, else
   * null), free_cancellation_text, no_prepayment, is_lowest, is_official_site,
   * is_member_rate, rooms_remaining, url (the link that opens this hotel on the
   * partner's site for these dates and guests) and url_type ("tripadvisor_clickout":
   * Tripadvisor's redirect link to the partner's property page; the partner's own URL is
   * not handed out without a browser click). Partners shown can vary with the visitor's
   * country.
   *
   * Each successful request uses 5 credits.
   *
   * Parameters:
   *   hotel_id (string): Tripadvisor location id of the hotel (the d-number in a
   *     Hotel_Review URL, or id from /hotels), e.g. 228694
   *   checkin (string): check-in date, YYYY-MM-DD, today or later (default: 30 days
   *     from today)
   *   checkout (string): check-out date, YYYY-MM-DD, after checkin, at most 30 nights
   *     (default: checkin + 2 nights)
   *   adults (integer): number of adults (1-16)
   *   rooms (integer): number of rooms (1-8)
   *   currency (string): ISO 4217 currency code for the prices, e.g. USD, EUR, GBP
   *   undefined (string)
   */
  hotelOffersAll(params?: HotelOffersAllParams): Promise<Record<string, any>>;
  /**
   * Live, dated hotel offers for a location: every hotel the location lists, in the
   * chosen order (sponsored placements left out), each with rank, id, name, URL, rating,
   * review count, lowest partner offer and featured partner offer (nightly price incl.
   * mandatory fees, formatted in the requested currency; null when no partner has
   * availability), award, image and neighborhood. Also returns the site's hotel count
   * for the location and whether partner offers had finished loading.
   *
   * Each successful request uses 5 credits.
   *
   * Parameters:
   *   geo (string): TripAdvisor geo_id (from /search), e.g. 187147 Paris, 60763 New
   *     York City
   *   checkInDate (string): check-in date, YYYY-MM-DD, today or later (default: 30
   *     days from today)
   *   checkOutDate (string): check-out date, YYYY-MM-DD, after checkInDate (default:
   *     checkInDate + 2 nights)
   *   adults (integer): number of adults (1-16)
   *   rooms (integer): number of rooms (1-8)
   *   childrenAges (string): comma-separated children ages 0-17, e.g. 4,9
   *   currency (string): ISO 4217 currency code for the prices, e.g. USD, EUR, GBP,
   *     TRY
   *   sort (string): POPULARITY (traveler ranked), BEST_VALUE, PRICE_LOW_TO_HIGH or
   *     DISTANCE (to the city center). One of: POPULARITY, BEST_VALUE,
   *     PRICE_LOW_TO_HIGH, DISTANCE
   *   limit (integer): Rows in one page, 1 to 100 (default 30)
   *   offset (integer): Rows to skip before the page starts (default 0)
   *   undefined (string)
   *   undefined (string)
   *   undefined (string)
   */
  hotelOffersV2(params?: HotelOffersV2Params): Promise<Record<string, any>>;
  /**
   * Hotels and other lodging in a location, 30 per page in the site's traveler-ranked
   * order (sponsored placements left out): rank, id, name, URL, rating, review count,
   * typical undated USD nightly price band, category ranking, accommodation type, phone,
   * address, coordinates, neighborhood, highlighted amenities, award and image. Also
   * returns the total number of hotels the location holds.
   *
   * Each successful request uses 5 credits.
   *
   * Parameters:
   *   geo (string): TripAdvisor geo_id of the city, region or country (from /search),
   *     e.g. 187147 for Paris
   *   page (integer): 1-based page of 30 results (page N holds ranks 30*(N-1)+1 to
   *     30*N)
   *   limit (integer): Rows in one page, 1 to 200 (default 50)
   *   offset (integer): Rows to skip before the page starts (default 0)
   *   undefined (string)
   *   undefined (string)
   *   undefined (string)
   */
  hotels(params?: HotelsParams): Promise<Record<string, any>>;
  /**
   * Up to the first 1000 hotels of a location in one call, in the site's traveler-ranked
   * order (sponsored placements left out), with the same fields as /hotels, plus the
   * location's total hotel count (which may exceed what is returned).
   *
   * Each successful request uses 5 credits.
   *
   * Parameters:
   *   geo (string): TripAdvisor geo_id of the city, region or country (from /search),
   *     e.g. 187147 for Paris
   *   limit (integer): Rows in one page, 1 to 1000 (default 100)
   *   offset (integer): Rows to skip before the page starts (default 0)
   *   undefined (string)
   *   undefined (string)
   *   undefined (string)
   */
  hotelsAll(params?: HotelsAllParams): Promise<Record<string, any>>;
  /**
   * The first 100 photos of one place (hotel, restaurant or attraction) in the site's
   * gallery order, with the place's total photo count: photo id, largest rendition URL
   * and size, caption, author, author profile, who supplied it (TRAVELER, OWNER,
   * MANAGEMENT, ...) and upload time.
   *
   * Each successful request uses 5 credits.
   *
   * Parameters:
   *   id (string): TripAdvisor place id (the id the list endpoints return, the d<id>
   *     in a place URL), e.g. 294555
   *   limit (integer): Rows in one page, 1 to 30 (default 10)
   *   offset (integer): Rows to skip before the page starts (default 0)
   *   undefined (string)
   *   undefined (string)
   *   undefined (string)
   */
  photos(params?: PhotosParams): Promise<Record<string, any>>;
  /**
   * The photo gallery of one place (hotel, restaurant or attraction), up to 100 photos
   * in the site's gallery order, with the place's total photo count: photo id, largest
   * rendition URL and size, caption, author, author profile, who supplied it (TRAVELER,
   * OWNER, MANAGEMENT, ...) and upload time.
   *
   * Each successful request uses 5 credits.
   *
   * Parameters:
   *   id (string): TripAdvisor place id (the id the list endpoints return, the d<id>
   *     in a place URL), e.g. 250927
   *   limit (integer): Rows in one page, 1 to 100 (default 100)
   *   offset (integer): Rows to skip before the page starts (default 0)
   *   undefined (string)
   *   undefined (string)
   *   undefined (string)
   */
  photosV2(params?: PhotosV2Params): Promise<Record<string, any>>;
  /**
   * Full detail for one place (hotel, restaurant or attraction): name, rating, review
   * count, ranking in its city, price level, description, photo count, phone, address,
   * coordinates, image, URL, plus amenities (hotels), cuisines (restaurants), opening
   * hours and category. Works for any place id.
   *
   * Each successful request uses 5 credits.
   *
   * Parameters:
   *   id (string): TripAdvisor place id (the id field of a list row, the d<id> in a
   *     place URL), e.g. 250927
   *   geo (string): geo_id of the city the place belongs to (the geo_id of a list
   *     row), e.g. 187147; used to locate the place's list row when its own page does
   *     not say
   *   type (string): hotel, restaurant or attraction; the place's real type wins when
   *     they differ. One of: hotel, restaurant, attraction
   *   undefined (string)
   */
  place(params?: PlaceParams): Promise<Record<string, any>>;
  /**
   * Full detail for up to 50 places in one call, one record per id in the order given:
   * type, name, geo_id, rating, review count, ranking, price level, description, photo
   * count, phone, website, address, coordinates, image, URL, categories, cuisines,
   * opening hours, category and the first photos. An id that fails gives {id,
   * error:{code, message}} instead (codes: invalid_id, not_found, not_a_place,
   * upstream_error).
   *
   * Each successful request uses 5 credits.
   *
   * Parameters:
   *   ids (string): comma list of up to 50 TripAdvisor place ids (hotels, restaurants
   *     or attractions from any list endpoint)
   *   photos (integer): photos per place, 0 to 20 (0 leaves them out)
   *   limit (integer): Rows in one page, 1 to 50 (default 50)
   *   offset (integer): Rows to skip before the page starts (default 0)
   *   undefined (string)
   *   undefined (string)
   *   undefined (string)
   */
  placesBatch(params?: PlacesBatchParams): Promise<Record<string, any>>;
  /**
   * Same as /places-batch, plus where each place's coordinates came from:
   * coordinates.source is place_page (the place's own page) or city_centre (the centre
   * of its city, for tours and places the site never pinned), and coordinates.precise is
   * true only for place_page.
   *
   * Each successful request uses 5 credits.
   *
   * Parameters:
   *   ids (string): comma list of up to 50 TripAdvisor place ids (hotels, restaurants
   *     or attractions from any list endpoint)
   *   photos (integer): photos per place, 0 to 20 (0 leaves them out)
   *   limit (integer): Rows in one page, 1 to 50 (default 50)
   *   offset (integer): Rows to skip before the page starts (default 0)
   *   undefined (string)
   *   undefined (string)
   *   undefined (string)
   */
  placesBatchV2(params?: PlacesBatchV2Params): Promise<Record<string, any>>;
  /**
   * Places inside a map box, in the site's order (up to 750 attractions or restaurants,
   * up to 100 hotels): attractions, restaurants or hotels, each with id, name, geo_id,
   * URL, coordinates, rating, review count, categories and award; restaurants and hotels
   * also carry ranking, price level, phone, address and a thumbnail, restaurants their
   * website and opening hours. Also returns how many places the box holds and whether
   * the site capped that count (750 for attractions and restaurants: zoom in for the
   * rest).
   *
   * Each successful request uses 5 credits.
   *
   * Parameters:
   *   north (number): northern edge, latitude in decimal degrees (-90 to 90, above
   *     south)
   *   south (number): southern edge, latitude in decimal degrees (-90 to 90)
   *   east (number): eastern edge, longitude in decimal degrees (-180 to 180, above
   *     west; split a box that crosses the 180th meridian)
   *   west (number): western edge, longitude in decimal degrees (-180 to 180)
   *   type (string): attractions, restaurants or hotels. One of: attractions,
   *     restaurants, hotels
   *   limit (integer): Rows in one page, 1 to 100 (default 50)
   *   offset (integer): Rows to skip before the page starts (default 0)
   *   undefined (string)
   *   undefined (string)
   *   undefined (string)
   */
  placesInArea(params?: PlacesInAreaParams): Promise<Record<string, any>>;
  /**
   * Restaurants in a location, 30 per page in the site's highest-rated order: rank, id,
   * name, URL, rating, review count, price range, cuisines, phone, address, coordinates,
   * image and whether it takes reservations. Also returns the total number of
   * restaurants the location lists.
   *
   * Each successful request uses 5 credits.
   *
   * Parameters:
   *   geo (string): TripAdvisor geo_id of a city (from /search), e.g. 187147 for Paris
   *   page (integer): 1-based page of 30 results (page N holds ranks 30*(N-1)+1 to
   *     30*N)
   *   limit (integer): Rows in one page, 1 to 200 (default 50)
   *   offset (integer): Rows to skip before the page starts (default 0)
   *   undefined (string)
   *   undefined (string)
   *   undefined (string)
   */
  restaurants(params?: RestaurantsParams): Promise<Record<string, any>>;
  /**
   * Restaurants in a location, 30 per page in the site's highest-rated order, optionally
   * filtered by cuisine and price range. Each row has rank, id, name, URL, rating,
   * review count, price range, cuisines, phone, address, coordinates, image,
   * reservations flag and opening hours per day (mon..sun, each a list of {open, close}
   * slots as HH:MM, empty when closed). Also returns the total matching count, whether a
   * next page exists and the cuisines and price ranges the location offers with their
   * counts.
   *
   * Each successful request uses 5 credits.
   *
   * Parameters:
   *   geo (string): TripAdvisor geo_id of a city (from /search), e.g. 293974 for
   *     Istanbul
   *   page (integer): 1-based page of 30 (page N returns ranks 30*(N-1)+1 to 30*N)
   *   cuisine (string): optional cuisine name or id (e.g. Seafood or 10643, Turkish or
   *     10663, Italian or 4617); comma-separate several to match any of them
   *   price (string): optional price range: cheap (Cheap Eats), mid (Mid-range) or
   *     fine (Fine Dining); comma-separate several, e.g. cheap,mid
   *   limit (integer): Rows in one page, 1 to 200 (default 50)
   *   offset (integer): Rows to skip before the page starts (default 0)
   *   undefined (string)
   *   undefined (string)
   *   undefined (string)
   */
  restaurantsV2(params?: RestaurantsV2Params): Promise<Record<string, any>>;
  /**
   * Traveler reviews of one place (hotel, restaurant or attraction), newest first, 15
   * per page: id, rating, title, text, published date, stay/visit date (the site gives
   * the month; given as its last day), trip type, reviewer name, helpful votes and the
   * owner's response.
   *
   * Each successful request uses 5 credits.
   *
   * Parameters:
   *   id (string): TripAdvisor place id (the id from a list endpoint, the d<id> in a
   *     place URL), e.g. 250927
   *   geo (string): optional geo_id of the place; when given it must be numeric
   *     (reviews are looked up by id)
   *   type (string): optional place type (hotel, restaurant or attraction); reviews
   *     are looked up by id alone
   *   page (integer): 1-based page of 15 reviews
   *   limit (integer): Rows in one page, 1 to 200 (default 50)
   *   offset (integer): Rows to skip before the page starts (default 0)
   *   undefined (string)
   *   undefined (string)
   *   undefined (string)
   */
  reviews(params?: ReviewsParams): Promise<Record<string, any>>;
  /**
   * Resolve a place name to its 4 best-matching TripAdvisor geo locations (cities,
   * regions, countries), best first: geo_id, name, type, parent, coordinates and URL.
   *
   * Each successful request uses 5 credits.
   *
   * Parameters:
   *   q (string): place name to resolve, e.g. a city or country
   *   types (string): optional comma list of kinds to search instead of geos (geo,
   *     accommodation, attraction, attraction_product, eatery, airline, ship,
   *     cruise_line); omit for cities, regions and countries
   *   limit (integer): Rows in one page, 1 to 200 (default 50)
   *   offset (integer): Rows to skip before the page starts (default 0)
   *   undefined (string)
   *   undefined (string)
   *   undefined (string)
   */
  search(params?: SearchParams): Promise<Record<string, any>>;
  /**
   * Resolve a place or venue name to up to 10 TripAdvisor locations of any kind (cities,
   * hotels, attractions, tours, restaurants, ...): id, name, type, parent, coordinates,
   * URL and a thumbnail, optionally ranked toward a lat/lng point.
   *
   * Each successful request uses 5 credits.
   *
   * Parameters:
   *   q (string): place or venue name, e.g. a city, landmark or hotel
   *   lat (string): optional latitude to rank results near (give together with lng)
   *   lng (string): optional longitude to rank results near (give together with lat)
   *   types (string): optional comma list of kinds to search (geo, accommodation,
   *     attraction, attraction_product, eatery, airline, ship, cruise_line); omit for
   *     every kind
   *   limit (integer): Rows in one page, 1 to 200 (default 50)
   *   offset (integer): Rows to skip before the page starts (default 0)
   *   undefined (string)
   *   undefined (string)
   *   undefined (string)
   */
  searchV2(params?: SearchV2Params): Promise<Record<string, any>>;
  /**
   * Resolve a place or venue name to every TripAdvisor location the site's search
   * returns for it, up to 20 best matches of each kind, deduplicated and grouped by kind
   * in this order: cities and regions, hotels, attractions, tours, restaurants,
   * airlines, cruise ships, cruise lines. Each has id, name, type, parent, coordinates,
   * URL and a thumbnail; optionally ranked toward a lat/lng point and filtered by kind.
   *
   * Each successful request uses 5 credits.
   *
   * Parameters:
   *   q (string): place or venue name, e.g. a city, landmark or hotel
   *   lat (string): optional latitude to rank results near (give together with lng)
   *   lng (string): optional longitude to rank results near (give together with lat)
   *   types (string): optional comma list of kinds to keep: geo, accommodation,
   *     attraction, attraction_product, eatery, airline, ship, cruise_line (e.g. geo for
   *     cities and countries only); the filter keeps the ranking of the unfiltered list
   *   limit (integer): Rows in one page, 1 to 1000 (default 200)
   *   offset (integer): Rows to skip before the page starts (default 0)
   *   undefined (string)
   *   undefined (string)
   *   undefined (string)
   */
  searchV3(params?: SearchV3Params): Promise<Record<string, any>>;
}
