// Unofficial Tripadvisor API client for JavaScript and TypeScript.
// Not affiliated with Tripadvisor. Endpoint reference: https://maviapi.com/apis/tripadvisor

export const DEMO_KEY = "mvk_test_playground_5f3c1a8d";

/** An error status answered by the API. */
export class ApiError extends Error {
  constructor(status, code, message) {
    super(`${status} ${code}: ${message}`);
    this.name = "ApiError";
    this.status = status;
    this.code = code;
  }
}

export class TripadvisorClient {
  /**
   * With no apiKey it uses the MAVIAPI_API_KEY environment variable, then the
   * shared demo key.
   */
  constructor({ apiKey, baseUrl, timeout = 120_000, fetch: fetcher } = {}) {
    const env = globalThis.process?.env ?? {};
    this.apiKey = apiKey || env.MAVIAPI_API_KEY || DEMO_KEY;
    let root = baseUrl || env.MAVIAPI_BASE_URL || "https://api.maviapi.com";
    while (root.endsWith("/")) root = root.slice(0, -1);
    this.baseUrl = root + "/v1/sites/tripadvisor";
    this.timeout = timeout;
    this.fetch = fetcher ?? ((...args) => globalThis.fetch(...args));
  }

  /**
   * Top attractions in a location in traveler-favorite order, 30 per page.
   *
   * Page N holds ranks 30*(N-1)+1 to 30*N. The location's geo_id is returned too.
   *
   * Each successful request uses 5 credits.
   *
   * An answer is kept up to 6 hours and given again to the same request; `age` (or the
   * `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
   * `max_age=0` to read the site now.
   */
  attractions(params = {}) {
    return this.request("/attractions", params, []);
  }

  /**
   * Reviewed attractions in a location in traveler-favorite order, 30 site ranks per
   * page, optionally limited to one category.
   *
   * Attractions with no reviews yet are left out, so a page can hold fewer than 30. Also
   * returns the total count, whether a next page exists and the categories the location
   * offers with their counts.
   *
   * Each successful request uses 5 credits.
   *
   * An answer is kept up to 6 hours and given again to the same request; `age` (or the
   * `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
   * `max_age=0` to read the site now.
   */
  attractionsReviewed(params = {}) {
    return this.request("/attractions-reviewed", params, []);
  }

  /**
   * Trip planner in one call: a place name or geo_id resolved to its location, then its
   * attractions, hotels or restaurants listed 30 per page.
   *
   * Rows are those of /attractions-reviewed, /hotels or /restaurants-filtered plus type
   * and geo_id. Can attach the newest 15 reviews to the top N rows. An ambiguous or
   * unknown name answers 400 with the candidate places.
   *
   * Each successful request uses 5 credits.
   *
   * An answer is kept up to 6 hours and given again to the same request; `age` (or the
   * `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
   * `max_age=0` to read the site now.
   */
  explore(params = {}) {
    return this.request("/explore", params, []);
  }

  /**
   * One TripAdvisor geo location (city, district, region, country, continent) with its
   * chain of parent locations, nearest first.
   *
   * ancestors run from the nearest parent up to the continent, with "World" left out;
   * ancestors_complete is false if the chain could not be followed all the way up.
   * coordinates are null where the site gives none. With `ids`, returns {"results":
   * [...]}, one record per id in the order given; an id that fails comes back as
   * {"geo_id", "error"}.
   *
   * Each successful request uses 5 credits.
   *
   * An answer is kept up to 6 hours and given again to the same request; `age` (or the
   * `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
   * `max_age=0` to read the site now.
   */
  geo(params = {}) {
    return this.request("/geo", params, []);
  }

  /**
   * Live hotel price offers for a location and stay dates: the first 30 hotels in
   * traveler-ranked order.
   *
   * Prices are nightly, in USD, as the site shows them: the lowest partner offer and the
   * featured partner's offer.
   *
   * Each successful request uses 5 credits.
   *
   * An answer is kept up to 6 hours and given again to the same request; `age` (or the
   * `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
   * `max_age=0` to read the site now.
   */
  hotelOffers(params = {}) {
    return this.request("/hotel-offers", params, []);
  }

  /**
   * Every booking-site offer Tripadvisor lists for one hotel and stay (the full "View
   * all deals" list), cheapest first.
   *
   * Also returns the hotel, the stay, whether partners had finished answering and the
   * partners with no availability. free_cancellation is true when the partner shows it,
   * else null. url is Tripadvisor's redirect link to the partner's property page for
   * these dates and guests (url_type tripadvisor_clickout); the partner's own URL is not
   * handed out. Partners shown can vary with the visitor's country.
   *
   * Each successful request uses 5 credits.
   *
   * An answer is kept up to 6 hours and given again to the same request; `age` (or the
   * `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
   * `max_age=0` to read the site now.
   */
  hotelOffersAll(params = {}) {
    return this.request("/hotel-offers-all", params, []);
  }

  /**
   * Live hotel offers for a location and stay dates: every hotel the location lists, in
   * the chosen order, priced in the requested currency.
   *
   * Sponsored placements are left out. Offer prices are nightly including mandatory
   * fees, and null when no partner has availability. Also returns the site's hotel count
   * for the location and whether partner offers had finished loading.
   *
   * Each successful request uses 5 credits.
   *
   * An answer is kept up to 6 hours and given again to the same request; `age` (or the
   * `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
   * `max_age=0` to read the site now.
   */
  hotelOffersEveryHotel(params = {}) {
    return this.request("/hotel-offers-every-hotel", params, []);
  }

  /**
   * Hotels and other lodging in a location, 30 per page in traveler-ranked order.
   *
   * Sponsored placements are left out. The price is a typical undated USD nightly price
   * band. Also returns the total number of hotels the location holds.
   *
   * Each successful request uses 5 credits.
   *
   * An answer is kept up to 6 hours and given again to the same request; `age` (or the
   * `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
   * `max_age=0` to read the site now.
   */
  hotels(params = {}) {
    return this.request("/hotels", params, []);
  }

  /**
   * Up to the first 1000 hotels of a location in one call, in traveler-ranked order.
   *
   * Same rows as /hotels, sponsored placements left out. The location's total hotel
   * count is returned too and may exceed the rows returned.
   *
   * Each successful request uses 5 credits.
   *
   * An answer is kept up to 6 hours and given again to the same request; `age` (or the
   * `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
   * `max_age=0` to read the site now.
   */
  hotelsAll(params = {}) {
    return this.request("/hotels-all", params, []);
  }

  /**
   * The first 100 photos of one place (hotel, restaurant or attraction) in gallery
   * order.
   *
   * Also returns the place's total photo count. Each photo says who supplied it
   * (TRAVELER, OWNER, MANAGEMENT, ...).
   *
   * Each successful request uses 5 credits.
   *
   * An answer is kept up to 6 hours and given again to the same request; `age` (or the
   * `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
   * `max_age=0` to read the site now.
   */
  photos(params = {}) {
    return this.request("/photos", params, []);
  }

  /**
   * The photo gallery of one place (hotel, restaurant or attraction), up to 100 photos
   * in gallery order.
   *
   * Also returns the place's total photo count. Each photo says who supplied it
   * (TRAVELER, OWNER, MANAGEMENT, ...).
   *
   * Each successful request uses 5 credits.
   *
   * An answer is kept up to 6 hours and given again to the same request; `age` (or the
   * `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
   * `max_age=0` to read the site now.
   */
  photosGallery(params = {}) {
    return this.request("/photos-gallery", params, []);
  }

  /**
   * Full detail for one place (hotel, restaurant or attraction), for any place id.
   *
   * Amenities are given for hotels and cuisines for restaurants.
   *
   * Each successful request uses 5 credits.
   *
   * An answer is kept up to 6 hours and given again to the same request; `age` (or the
   * `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
   * `max_age=0` to read the site now.
   */
  place(params = {}) {
    return this.request("/place", params, []);
  }

  /**
   * Full detail for up to 50 places in one call, one record per id in the order given.
   *
   * An id that fails gives {id, error:{code, message}} instead of a record (codes:
   * invalid_id, not_found, not_a_place, upstream_error).
   *
   * Each successful request uses 5 credits.
   *
   * An answer is kept up to 6 hours and given again to the same request; `age` (or the
   * `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
   * `max_age=0` to read the site now.
   */
  placesBatch(params = {}) {
    return this.request("/places-batch", params, []);
  }

  /**
   * Full detail for up to 50 places in one call, like /places-batch, with where each
   * place's coordinates came from.
   *
   * coordinates.source is place_page (the place's own page) or city_centre (the centre
   * of its city, for tours and places the site never pinned). coordinates.precise is
   * true only for place_page.
   *
   * Each successful request uses 5 credits.
   *
   * An answer is kept up to 6 hours and given again to the same request; `age` (or the
   * `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
   * `max_age=0` to read the site now.
   */
  placesBatchSourced(params = {}) {
    return this.request("/places-batch-sourced", params, []);
  }

  /**
   * Attractions, restaurants or hotels inside a map box, in the site's order.
   *
   * Returns up to 750 attractions or restaurants and up to 100 hotels. Also returns how
   * many places the box holds and whether the site capped that count (750 for
   * attractions and restaurants): zoom in for the rest.
   *
   * Each successful request uses 5 credits.
   *
   * An answer is kept up to 6 hours and given again to the same request; `age` (or the
   * `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
   * `max_age=0` to read the site now.
   */
  placesInArea(params = {}) {
    return this.request("/places-in-area", params, []);
  }

  /**
   * Restaurants in a location, 30 per page in highest-rated order.
   *
   * Also returns the total number of restaurants the location lists.
   *
   * Each successful request uses 5 credits.
   *
   * An answer is kept up to 6 hours and given again to the same request; `age` (or the
   * `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
   * `max_age=0` to read the site now.
   */
  restaurants(params = {}) {
    return this.request("/restaurants", params, []);
  }

  /**
   * Restaurants in a location, 30 per page in highest-rated order, optionally filtered
   * by cuisine and price range.
   *
   * Opening hours come per day (mon..sun) as lists of {open, close} slots in HH:MM,
   * empty when closed. Also returns the total matching count, whether a next page exists
   * and the cuisines and price ranges the location offers with their counts.
   *
   * Each successful request uses 5 credits.
   *
   * An answer is kept up to 6 hours and given again to the same request; `age` (or the
   * `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
   * `max_age=0` to read the site now.
   */
  restaurantsFiltered(params = {}) {
    return this.request("/restaurants-filtered", params, []);
  }

  /**
   * Traveler reviews of one place (hotel, restaurant or attraction), newest first, 15
   * per page.
   *
   * The stay or visit date is given as the last day of the month the site shows.
   *
   * Each successful request uses 5 credits.
   *
   * An answer is kept up to 6 hours and given again to the same request; `age` (or the
   * `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
   * `max_age=0` to read the site now.
   */
  reviews(params = {}) {
    return this.request("/reviews", params, []);
  }

  /**
   * Resolve a place name to its 4 best-matching TripAdvisor geo locations (cities,
   * regions, countries), best first: geo_id, name, type, parent, coordinates and URL.
   *
   * Each successful request uses 5 credits.
   *
   * An answer is kept up to 6 hours and given again to the same request; `age` (or the
   * `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
   * `max_age=0` to read the site now.
   */
  search(params = {}) {
    return this.request("/search", params, []);
  }

  /**
   * Resolve a place or venue name to TripAdvisor locations, up to 20 best matches of
   * each kind, grouped by kind.
   *
   * Kinds come in this order: cities and regions, hotels, attractions, tours,
   * restaurants, airlines, cruise ships, cruise lines. Results are deduplicated, can be
   * ranked toward a lat/lng point and filtered by kind.
   *
   * Each successful request uses 5 credits.
   *
   * An answer is kept up to 6 hours and given again to the same request; `age` (or the
   * `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
   * `max_age=0` to read the site now.
   */
  searchGrouped(params = {}) {
    return this.request("/search-grouped", params, []);
  }

  /**
   * Resolve a place or venue name to up to 10 TripAdvisor locations of any kind (cities,
   * hotels, attractions, tours, restaurants), optionally ranked toward a lat/lng point.
   *
   * Each successful request uses 5 credits.
   *
   * An answer is kept up to 6 hours and given again to the same request; `age` (or the
   * `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
   * `max_age=0` to read the site now.
   */
  searchPlaces(params = {}) {
    return this.request("/search-places", params, []);
  }

  /** GET one endpoint path. Parameters named in the path go there, the rest in the query. */
  async request(path, params = {}, required = []) {
    for (const name of required) {
      if (params[name] == null) throw new TypeError(`Missing required parameter: ${name}`);
    }
    const query = new URLSearchParams();
    for (const [name, value] of Object.entries(params)) {
      if (value == null) continue;
      const token = `{${name}}`;
      if (path.includes(token)) path = path.replace(token, encodeURIComponent(String(value)));
      else query.set(name, String(value));
    }
    const search = query.toString();
    const response = await this.fetch(this.baseUrl + path + (search ? `?${search}` : ""), {
      headers: {
        Authorization: `Bearer ${this.apiKey}`,
        Accept: "application/json",
        "User-Agent": "tripadvisor-unofficial-sdk/0.1.0 (javascript)",
      },
      signal: AbortSignal.timeout(this.timeout),
    });
    const text = await response.text();
    let body = null;
    try {
      body = JSON.parse(text);
    } catch {}
    if (!response.ok) {
      throw new ApiError(response.status, body?.error ?? "http_error", body?.message ?? text.slice(0, 200));
    }
    return body;
  }
}
