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
   * Top attractions / things to do in a location, in the site's traveler-favorite order,
   * 30 per page: rank, id, name, URL, rating, review count, category, price teaser,
   * description, coordinates and image, plus the location's geo_id.
   *
   * Each successful request uses 5 credits.
   */
  attractions(params = {}) {
    return this.request("/attractions", params, []);
  }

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
   */
  attractionsReviewed(params = {}) {
    return this.request("/attractions-reviewed", params, []);
  }

  /**
   * Trip planner in one call: a place name (or geo_id) is resolved to its TripAdvisor
   * location, then its attractions, hotels or restaurants are listed 30 per page in the
   * site's order (the rows of /attractions-reviewed, /hotels or /restaurants-filtered
   * plus type and geo_id), optionally with the newest 15 reviews attached to the top N
   * rows. An ambiguous or unknown name answers 400 with the candidate places.
   *
   * Each successful request uses 5 credits.
   */
  explore(params = {}) {
    return this.request("/explore", params, []);
  }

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
   */
  geo(params = {}) {
    return this.request("/geo", params, []);
  }

  /**
   * Live hotel price offers for a location and stay, the first 30 hotels in the site's
   * traveler-ranked order: id, name, URL, rating, review count, lowest partner offer and
   * the featured partner's offer (nightly, in USD, as the site shows them), award, image
   * and neighborhood.
   *
   * Each successful request uses 5 credits.
   */
  hotelOffers(params = {}) {
    return this.request("/hotel-offers", params, []);
  }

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
   */
  hotelOffersAll(params = {}) {
    return this.request("/hotel-offers-all", params, []);
  }

  /**
   * Live, dated hotel offers for a location: every hotel the location lists, in the
   * chosen order (sponsored placements left out), each with rank, id, name, URL, rating,
   * review count, lowest partner offer and featured partner offer (nightly price incl.
   * mandatory fees, formatted in the requested currency; null when no partner has
   * availability), award, image and neighborhood. Also returns the site's hotel count
   * for the location and whether partner offers had finished loading.
   *
   * Each successful request uses 5 credits.
   */
  hotelOffersEveryHotel(params = {}) {
    return this.request("/hotel-offers-every-hotel", params, []);
  }

  /**
   * Hotels and other lodging in a location, 30 per page in the site's traveler-ranked
   * order (sponsored placements left out): rank, id, name, URL, rating, review count,
   * typical undated USD nightly price band, category ranking, accommodation type, phone,
   * address, coordinates, neighborhood, highlighted amenities, award and image. Also
   * returns the total number of hotels the location holds.
   *
   * Each successful request uses 5 credits.
   */
  hotels(params = {}) {
    return this.request("/hotels", params, []);
  }

  /**
   * Up to the first 1000 hotels of a location in one call, in the site's traveler-ranked
   * order (sponsored placements left out), with the same fields as /hotels, plus the
   * location's total hotel count (which may exceed what is returned).
   *
   * Each successful request uses 5 credits.
   */
  hotelsAll(params = {}) {
    return this.request("/hotels-all", params, []);
  }

  /**
   * The first 100 photos of one place (hotel, restaurant or attraction) in the site's
   * gallery order, with the place's total photo count: photo id, largest rendition URL
   * and size, caption, author, author profile, who supplied it (TRAVELER, OWNER,
   * MANAGEMENT, ...) and upload time.
   *
   * Each successful request uses 5 credits.
   */
  photos(params = {}) {
    return this.request("/photos", params, []);
  }

  /**
   * The photo gallery of one place (hotel, restaurant or attraction), up to 100 photos
   * in the site's gallery order, with the place's total photo count: photo id, largest
   * rendition URL and size, caption, author, author profile, who supplied it (TRAVELER,
   * OWNER, MANAGEMENT, ...) and upload time.
   *
   * Each successful request uses 5 credits.
   */
  photosGallery(params = {}) {
    return this.request("/photos-gallery", params, []);
  }

  /**
   * Full detail for one place (hotel, restaurant or attraction): name, rating, review
   * count, ranking in its city, price level, description, photo count, phone, address,
   * coordinates, image, URL, plus amenities (hotels), cuisines (restaurants), opening
   * hours and category. Works for any place id.
   *
   * Each successful request uses 5 credits.
   */
  place(params = {}) {
    return this.request("/place", params, []);
  }

  /**
   * Full detail for up to 50 places in one call, one record per id in the order given:
   * type, name, geo_id, rating, review count, ranking, price level, description, photo
   * count, phone, website, address, coordinates, image, URL, categories, cuisines,
   * opening hours, category and the first photos. An id that fails gives {id,
   * error:{code, message}} instead (codes: invalid_id, not_found, not_a_place,
   * upstream_error).
   *
   * Each successful request uses 5 credits.
   */
  placesBatch(params = {}) {
    return this.request("/places-batch", params, []);
  }

  /**
   * Same as /places-batch, plus where each place's coordinates came from:
   * coordinates.source is place_page (the place's own page) or city_centre (the centre
   * of its city, for tours and places the site never pinned), and coordinates.precise is
   * true only for place_page.
   *
   * Each successful request uses 5 credits.
   */
  placesBatchSourced(params = {}) {
    return this.request("/places-batch-sourced", params, []);
  }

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
   */
  placesInArea(params = {}) {
    return this.request("/places-in-area", params, []);
  }

  /**
   * Restaurants in a location, 30 per page in the site's highest-rated order: rank, id,
   * name, URL, rating, review count, price range, cuisines, phone, address, coordinates,
   * image and whether it takes reservations. Also returns the total number of
   * restaurants the location lists.
   *
   * Each successful request uses 5 credits.
   */
  restaurants(params = {}) {
    return this.request("/restaurants", params, []);
  }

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
   */
  restaurantsFiltered(params = {}) {
    return this.request("/restaurants-filtered", params, []);
  }

  /**
   * Traveler reviews of one place (hotel, restaurant or attraction), newest first, 15
   * per page: id, rating, title, text, published date, stay/visit date (the site gives
   * the month; given as its last day), trip type, reviewer name, helpful votes and the
   * owner's response.
   *
   * Each successful request uses 5 credits.
   */
  reviews(params = {}) {
    return this.request("/reviews", params, []);
  }

  /**
   * Resolve a place name to its 4 best-matching TripAdvisor geo locations (cities,
   * regions, countries), best first: geo_id, name, type, parent, coordinates and URL.
   *
   * Each successful request uses 5 credits.
   */
  search(params = {}) {
    return this.request("/search", params, []);
  }

  /**
   * Resolve a place or venue name to every TripAdvisor location the site's search
   * returns for it, up to 20 best matches of each kind, deduplicated and grouped by kind
   * in this order: cities and regions, hotels, attractions, tours, restaurants,
   * airlines, cruise ships, cruise lines. Each has id, name, type, parent, coordinates,
   * URL and a thumbnail; optionally ranked toward a lat/lng point and filtered by kind.
   *
   * Each successful request uses 5 credits.
   */
  searchGrouped(params = {}) {
    return this.request("/search-grouped", params, []);
  }

  /**
   * Resolve a place or venue name to up to 10 TripAdvisor locations of any kind (cities,
   * hotels, attractions, tours, restaurants, ...): id, name, type, parent, coordinates,
   * URL and a thumbnail, optionally ranked toward a lat/lng point.
   *
   * Each successful request uses 5 credits.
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
