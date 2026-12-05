# Tripadvisor Unofficial SDK

Unofficial **Tripadvisor API** client for Python, JavaScript/TypeScript, Go, PHP, Ruby, Java and C#. Trip-planning data from Tripadvisor: geo search plus attractions, restaurants and hotels by location (geo_id), with ratings, reviews, price and coordinates. Resolve a place name with /search, then list with /attractions, /restaurants, /hotels.

- **21 endpoints**, each returning JSON, with one method per endpoint in every language.
- **Works with no setup.** With no key, a client uses a shared demo key (30 requests a minute and 300 a day per network).
- **Your own key lifts the limit.** [Create a free key](https://maviapi.com/sign-up?utm_source=github&utm_medium=readme&utm_campaign=sdk-tripadvisor): a 7-day trial with 5,000 credits, no card.
- **Kept working.** The API is hosted by [maviapi](https://maviapi.com/apis/tripadvisor?utm_source=github&utm_medium=readme&utm_campaign=sdk-tripadvisor), which monitors it and repairs it when the website changes.

> This project is not affiliated with, endorsed by or sponsored by Tripadvisor (tripadvisor.com). All trademarks belong to their owners.

## Quick start

### Python

```bash
pip install "git+https://github.com/maviapi-sdks/tripadvisor-unofficial-sdk#subdirectory=python"
```

```python
from tripadvisor_sdk import TripadvisorClient

client = TripadvisorClient()  # or TripadvisorClient("mvk_live_...")
result = client.explore(q="Paris, France", kind="restaurants")
print(result)
```

### JavaScript / TypeScript

```bash
npm install github:maviapi-sdks/tripadvisor-unofficial-sdk
```

```javascript
import { TripadvisorClient } from "tripadvisor-unofficial-sdk";

const client = new TripadvisorClient(); // or new TripadvisorClient({ apiKey: "mvk_live_..." })
const result = await client.explore({ q: "Paris, France", kind: "restaurants" });
console.log(result);
```

### Go

```bash
go get github.com/maviapi-sdks/tripadvisor-unofficial-sdk
```

```go
package main

import (
	"context"
	"fmt"
	"log"

	tripadvisor "github.com/maviapi-sdks/tripadvisor-unofficial-sdk"
)

func main() {
	client := tripadvisor.New("") // or tripadvisor.New("mvk_live_...")
	result, err := client.Explore(context.Background(), tripadvisor.Params{"q": "Paris, France", "kind": "restaurants"})
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println(string(result))
}
```

### PHP

```bash
composer config repositories.tripadvisor-unofficial-sdk vcs https://github.com/maviapi-sdks/tripadvisor-unofficial-sdk
composer require maviapi-sdks/tripadvisor-unofficial-sdk:dev-main
```

```php
<?php

require 'vendor/autoload.php';

use TripadvisorSdk\TripadvisorClient;

$client = new TripadvisorClient(); // or new TripadvisorClient('mvk_live_...')
$result = $client->explore(q: 'Paris, France', kind: 'restaurants');
print_r($result);
```

### Ruby

```ruby
# Gemfile
gem "tripadvisor_sdk", git: "https://github.com/maviapi-sdks/tripadvisor-unofficial-sdk", branch: "main"
```

```ruby
require "tripadvisor_sdk"

client = TripadvisorSdk::Client.new # or TripadvisorSdk::Client.new(api_key: "mvk_live_...")
result = client.explore(q: "Paris, France", kind: "restaurants")
puts result
```

### Java

```xml
<!-- pom.xml: the JitPack repository, then the dependency -->
<repository>
  <id>jitpack.io</id>
  <url>https://jitpack.io</url>
</repository>

<dependency>
  <groupId>com.github.maviapi-sdks</groupId>
  <artifactId>tripadvisor-unofficial-sdk</artifactId>
  <version>main-SNAPSHOT</version>
</dependency>
```

The client is one file with no dependencies, so you can also copy [`TripadvisorClient.java`](java/src/main/java/com/maviapi/tripadvisor/TripadvisorClient.java) into your project.

```java
import com.maviapi.tripadvisor.TripadvisorClient;
import java.util.Map;

public class Example {
    public static void main(String[] args) {
        TripadvisorClient client = new TripadvisorClient(); // or new TripadvisorClient("mvk_live_...")
        String json = client.explore(Map.of("q", "Paris, France", "kind", "restaurants"));
        System.out.println(json);
    }
}
```

### C#

```bash
git clone https://github.com/maviapi-sdks/tripadvisor-unofficial-sdk
dotnet add reference tripadvisor-unofficial-sdk/csharp/TripadvisorSdk.csproj
```

The client is one file with no dependencies, so you can also copy [`TripadvisorClient.cs`](csharp/TripadvisorClient.cs) into your project.

```csharp
using TripadvisorSdk;

var client = new TripadvisorClient(); // or new TripadvisorClient("mvk_live_...")
var result = await client.ExploreAsync(new Dictionary<string, object?> { ["q"] = "Paris, France", ["kind"] = "restaurants" });
Console.WriteLine(result);
```

## Endpoints

| Endpoint | What it returns | Credits per call |
|---|---|---|
| [`GET /attractions`](#get-attractions) | Top attractions in a location in traveler-favorite order, 30 per page. | 5 |
| [`GET /attractions-reviewed`](#get-attractions-reviewed) | Reviewed attractions in a location in traveler-favorite order, 30 site ranks per page, optionally limited to one category. | 5 |
| [`GET /explore`](#get-explore) | Trip planner in one call: a place name or geo_id resolved to its location, then its attractions, hotels or restaurants listed 30 per page. | 5 |
| [`GET /geo`](#get-geo) | One TripAdvisor geo location (city, district, region, country, continent) with its chain of parent locations, nearest first. | 5 |
| [`GET /hotel-offers`](#get-hotel-offers) | Live hotel price offers for a location and stay dates: the first 30 hotels in traveler-ranked order. | 5 |
| [`GET /hotel-offers-all`](#get-hotel-offers-all) | Every booking-site offer Tripadvisor lists for one hotel and stay (the full "View all deals" list), cheapest first. | 5 |
| [`GET /hotel-offers-every-hotel`](#get-hotel-offers-every-hotel) | Live hotel offers for a location and stay dates: every hotel the location lists, in the chosen order, priced in the requested currency. | 5 |
| [`GET /hotels`](#get-hotels) | Hotels and other lodging in a location, 30 per page in traveler-ranked order. | 5 |
| [`GET /hotels-all`](#get-hotels-all) | Up to the first 1000 hotels of a location in one call, in traveler-ranked order. | 5 |
| [`GET /photos`](#get-photos) | The first 100 photos of one place (hotel, restaurant or attraction) in gallery order. | 5 |
| [`GET /photos-gallery`](#get-photos-gallery) | The photo gallery of one place (hotel, restaurant or attraction), up to 100 photos in gallery order. | 5 |
| [`GET /place`](#get-place) | Full detail for one place (hotel, restaurant or attraction), for any place id. | 5 |
| [`GET /places-batch`](#get-places-batch) | Full detail for up to 50 places in one call, one record per id in the order given. | 5 |
| [`GET /places-batch-sourced`](#get-places-batch-sourced) | Full detail for up to 50 places in one call, like /places-batch, with where each place's coordinates came from. | 5 |
| [`GET /places-in-area`](#get-places-in-area) | Attractions, restaurants or hotels inside a map box, in the site's order. | 5 |
| [`GET /restaurants`](#get-restaurants) | Restaurants in a location, 30 per page in highest-rated order. | 5 |
| [`GET /restaurants-filtered`](#get-restaurants-filtered) | Restaurants in a location, 30 per page in highest-rated order, optionally filtered by cuisine and price range. | 5 |
| [`GET /reviews`](#get-reviews) | Traveler reviews of one place (hotel, restaurant or attraction), newest first, 15 per page. | 5 |
| [`GET /search`](#get-search) | Resolve a place name to its 4 best-matching TripAdvisor geo locations (cities, regions, countries), best first: geo_id, name, type, parent, coordinates and URL. | 5 |
| [`GET /search-grouped`](#get-search-grouped) | Resolve a place or venue name to TripAdvisor locations, up to 20 best matches of each kind, grouped by kind. | 5 |
| [`GET /search-places`](#get-search-places) | Resolve a place or venue name to up to 10 TripAdvisor locations of any kind (cities, hotels, attractions, tours, restaurants), optionally ranked toward a lat/lng point. | 5 |

Try each one in the browser on the [Tripadvisor API page](https://maviapi.com/apis/tripadvisor?utm_source=github&utm_medium=readme&utm_campaign=sdk-tripadvisor).

## Authentication

A client takes the key you give it. With none, it reads the `MAVIAPI_API_KEY` environment variable, and then uses the shared demo key (30 requests a minute and 300 a day per network). To get your own, [sign up](https://maviapi.com/sign-up?utm_source=github&utm_medium=readme&utm_campaign=sdk-tripadvisor) and create a key on the [keys page](https://maviapi.com/dashboard/keys). A successful request uses the credits its endpoint lists; a failed request is free. Plans are on the [pricing page](https://maviapi.com/pricing?utm_source=github&utm_medium=readme&utm_campaign=sdk-tripadvisor).

## Errors

A request the API answers with an error status raises an `ApiError` (in Go, returns an `*Error`) with the HTTP status, a machine-readable code and a message. In Java it carries the status and the response body.

| Status | Code | Meaning |
|---|---|---|
| 400 | `bad_request` | A parameter is missing or cannot be used (`bad_request`), or, with the `x-maviapi-strict: 1` request header, a query param the operation does not take was sent (`unknown_param`, with the names in `params`). |
| 401 | `missing_api_key` | No API key was sent, or the key is invalid or revoked (`missing_api_key`, `invalid_api_key`). |
| 402 | `credit_limit_reached` | The plan's credits for this period are used up. |
| 403 | `account_banned` | The account that owns the key is suspended. |
| 410 | `cursor_expired` | The stored copy of the list this cursor walks is gone. Start the list again without cursor. |
| 429 | `rate_limited` | Too many requests for this key (`rate_limited`), or too many at once for its plan (`concurrency_limited`). Wait the number of seconds in `Retry-After`. |
| 502 | `scrape_failed` | The source site could not be read this time. Retrying later usually works. |

## Endpoint reference

Base URL: `https://api.maviapi.com/v1/sites/tripadvisor`. API version 2026-12-02. The same contract is in [`openapi.json`](openapi.json).

### `GET /attractions`

Top attractions in a location in traveler-favorite order, 30 per page.

Page N holds ranks 30*(N-1)+1 to 30*N. The location's geo_id is returned too.

Each successful request uses 5 credits.

An answer is kept up to 6 hours and given again to the same request; `age` (or the `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or `max_age=0` to read the site now.

Methods: `attractions` (Python, JavaScript/TypeScript, PHP, Ruby, Java) · `Attractions` (Go) · `AttractionsAsync` (C#)

Parameters:

- `geo` (string, optional): TripAdvisor geo_id of the city, region or country (from /search), e.g. 187147 for Paris. Example: `187147`.
- `page` (integer, optional): 1-based page of 30 results (page N holds ranks 30*(N-1)+1 to 30*N). Example: `1`.
- `limit` (integer, optional): Rows in one page, 1 to 200 (default 50).
- `offset` (integer, optional): Rows to skip before the page starts (default 0).
- `fields` (string, optional): Row fields to keep in a list answer, comma separated (at most 50). A dot reaches into an object, or into each object of an array (venue.city). A name no row has is a 400 that lists the fields a row has.
- `cursor` (string, optional): pagination.next_cursor of the previous page, sent with the same other params: the next page of the same stored copy of the list, so a walk never skips or repeats a row when the cache refreshes or the site reorders. A cursor for other params is 400 invalid_cursor; a copy that is gone is 410 cursor_expired (start again without cursor).
- `max_age` (integer, optional): Serve a stored answer only when it was read at most this many seconds ago (0 to 86400); older, the site is read again. Without it a stored answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is refresh=true. Any other value is 400 invalid_max_age.

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "location": {
      "geo_id": "187147"
    },
    "attractions": [
      {
        "rank": 1,
        "id": "188151",
        "name": "Eiffel Tower",
        "url": "https://www.tripadvisor.com/Attraction_Review-g187147-d188151-Reviews-Eiffel_Tower-Paris_Ile_de_France.html",
        "rating": 4.6,
        "review_count": 144157,
        "category": "Points of Interest & Landmarks • Observation Decks & Towers",
        "price": "Admission tickets from $42",
        "description": "Completed in 1889, this colossal landmark, although initially hated by many Parisians, is now a famous symbol of French civic pride.",
        "coordinates": {
          "latitude": 48.858353,
          "longitude": 2.294464
        },
        "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/1a/9e/7f/9d/eiffeltoren.jpg?w=1200&h=-1&s=1",
        "geo_id": "187147"
      }
    ],
    "pagination": {
      "count": 30,
      "has_more": true,
      "next_cursor": "WzEsImVlYzg3ZTgzIixudWxsLDAseyJwYWdlIjoyfV0"
    },
    "fetched_at": "2026-11-27T17:54:52.478Z",
    "age": 0
  },
  "cached": null,
  "source": null,
  "pagination": {
    "total": null,
    "limit": null,
    "offset": null,
    "count": null,
    "has_more": null,
    "next_cursor": null
  },
  "fetched_at": "2026-11-25T09:30:00.000Z",
  "age": 0
}
```

</details>

### `GET /attractions-reviewed`

Reviewed attractions in a location in traveler-favorite order, 30 site ranks per page, optionally limited to one category.

Attractions with no reviews yet are left out, so a page can hold fewer than 30. Also returns the total count, whether a next page exists and the categories the location offers with their counts.

Each successful request uses 5 credits.

An answer is kept up to 6 hours and given again to the same request; `age` (or the `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or `max_age=0` to read the site now.

Methods: `attractions_reviewed` (Python, Ruby) · `attractionsReviewed` (JavaScript/TypeScript, PHP, Java) · `AttractionsReviewed` (Go) · `AttractionsReviewedAsync` (C#)

Parameters:

- `geo` (string, optional): TripAdvisor geo_id of the city, region or country (from /search), e.g. 293974 for Istanbul. Example: `293974`.
- `page` (integer, optional): 1-based page of 30 site ranks (page N covers ranks 30*(N-1)+1 to 30*N). Example: `1`.
- `category` (string, optional): optional category id: 47 Sights & Landmarks, 49 Museums, 57 Nature & Parks, 56 Fun & Games, 20 Nightlife, 40 Spas & Wellness, 41 Classes & Workshops, 48 Zoos & Aquariums, 52 Water & Amusement Parks, 53 Casinos & Gambling, 55 Boat Tours & Water Sports.
- `max_age` (integer, optional): Serve a stored answer only when it was read at most this many seconds ago (0 to 86400); older, the site is read again. Without it a stored answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is refresh=true. Any other value is 400 invalid_max_age.

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "location": {
      "geo_id": "293974"
    },
    "page": 1,
    "page_size": 30,
    "category": null,
    "total": 6808,
    "has_next_page": true,
    "available_categories": [
      {
        "id": "47",
        "name": "Sights & Landmarks",
        "count": 831
      }
    ],
    "attractions": [
      {
        "rank": 1,
        "id": "294555",
        "name": "Basilica Cistern",
        "url": "https://www.tripadvisor.com/Attraction_Review-g293974-d294555-Reviews-Basilica_Cistern-Istanbul.html",
        "rating": 4.5,
        "review_count": 32881,
        "category": "Historic Sites • Ancient Ruins",
        "price": "Admission tickets from $58",
        "description": null,
        "coordinates": {
          "latitude": 41.00876,
          "longitude": 28.978268
        },
        "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/0c/3a/2c/dd/istanbul-36h-basilica.jpg?w=1200&h=-1&s=1",
        "categories": [
          {
            "id": "47",
            "name": "Sights & Landmarks"
          }
        ],
        "tags": [
          {
            "id": "11051",
            "name": "Historic Sites"
          }
        ],
        "neighborhood": "Sultanahmet",
        "geo_id": "293974"
      }
    ],
    "fetched_at": "2026-11-27T17:55:16.634Z",
    "age": 0
  },
  "cached": null,
  "source": null,
  "fetched_at": "2026-11-25T09:30:00.000Z",
  "age": 0
}
```

</details>

### `GET /explore`

Trip planner in one call: a place name or geo_id resolved to its location, then its attractions, hotels or restaurants listed 30 per page.

Rows are those of /attractions-reviewed, /hotels or /restaurants-filtered plus type and geo_id. Can attach the newest 15 reviews to the top N rows. An ambiguous or unknown name answers 400 with the candidate places.

Each successful request uses 5 credits.

An answer is kept up to 6 hours and given again to the same request; `age` (or the `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or `max_age=0` to read the site now.

Methods: `explore` (Python, JavaScript/TypeScript, PHP, Ruby, Java) · `Explore` (Go) · `ExploreAsync` (C#)

Parameters:

- `q` (string, optional): place name (city, region or country), qualified with its region or country when several places share the name ("Paris, France", "Paris, Texas"), or a numeric geo_id; case and accents are ignored. Example: `Paris, France`.
- `kind` (string, optional): what to list: attractions, hotels or restaurants. One of: `attractions`, `hotels`, `restaurants`. Example: `attractions`.
- `reviews` (integer, optional): attach the first page of reviews (15) to the top N rows of the page, 0 to 5; a failed lookup leaves that row's reviews null. Example: `0`.
- `page` (integer, optional): 1-based page of 30 (page N holds ranks 30*(N-1)+1 to 30*N); up to 333 for restaurants, 1000 otherwise. Example: `1`.
- `limit` (integer, optional): Rows in one page, 1 to 200 (default 50).
- `offset` (integer, optional): Rows to skip before the page starts (default 0).
- `fields` (string, optional): Row fields to keep in a list answer, comma separated (at most 50). A dot reaches into an object, or into each object of an array (venue.city). A name no row has is a 400 that lists the fields a row has.
- `cursor` (string, optional): pagination.next_cursor of the previous page, sent with the same other params: the next page of the same stored copy of the list, so a walk never skips or repeats a row when the cache refreshes or the site reorders. A cursor for other params is 400 invalid_cursor; a copy that is gone is 410 cursor_expired (start again without cursor).
- `max_age` (integer, optional): Serve a stored answer only when it was read at most this many seconds ago (0 to 86400); older, the site is read again. Without it a stored answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is refresh=true. Any other value is 400 invalid_max_age.

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "resolved": {
      "input": "Paris, France",
      "geo_id": "187147",
      "name": "Paris",
      "type": "CITY",
      "parent": "Ile-de-France, France"
    },
    "kind": "attractions",
    "page": 1,
    "page_size": 30,
    "total": 10000,
    "has_next_page": true,
    "items": [
      {
        "type": "attraction",
        "geo_id": "187147",
        "rank": 1,
        "id": "188151",
        "name": "Eiffel Tower",
        "url": "https://www.tripadvisor.com/Attraction_Review-g187147-d188151-Reviews-Eiffel_Tower-Paris_Ile_de_France.html",
        "rating": 4.6,
        "review_count": 144157,
        "category": "Points of Interest & Landmarks • Observation Decks & Towers",
        "price": "Admission Tickets Available",
        "description": "Completed in 1889, this colossal landmark, although initially hated by many Parisians, is now a famous symbol of French civic pride.",
        "coordinates": {
          "latitude": 48.858353,
          "longitude": 2.294464
        },
        "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/1a/9e/7f/9d/eiffeltoren.jpg?w=1200&h=-1&s=1",
        "categories": [
          {
            "id": "47",
            "name": "Sights & Landmarks"
          }
        ],
        "tags": [
          {
            "id": "11160",
            "name": "Points of Interest & Landmarks"
          }
        ],
        "neighborhood": "Tour Eiffel / Invalides"
      }
    ],
    "pagination": {
      "count": 30,
      "has_more": true,
      "next_cursor": "WzEsIjhmYjc2OGM5IixudWxsLDAseyJwYWdlIjoyfV0"
    },
    "fetched_at": "2026-11-27T17:54:55.320Z",
    "age": 0
  },
  "cached": null,
  "source": null,
  "pagination": {
    "total": null,
    "limit": null,
    "offset": null,
    "count": null,
    "has_more": null,
    "next_cursor": null
  },
  "fetched_at": "2026-11-25T09:30:00.000Z",
  "age": 0
}
```

</details>

### `GET /geo`

One TripAdvisor geo location (city, district, region, country, continent) with its chain of parent locations, nearest first.

ancestors run from the nearest parent up to the continent, with "World" left out; ancestors_complete is false if the chain could not be followed all the way up. coordinates are null where the site gives none. With `ids`, returns {"results": [...]}, one record per id in the order given; an id that fails comes back as {"geo_id", "error"}.

Each successful request uses 5 credits.

An answer is kept up to 6 hours and given again to the same request; `age` (or the `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or `max_age=0` to read the site now.

Methods: `geo` (Python, JavaScript/TypeScript, PHP, Ruby, Java) · `Geo` (Go) · `GeoAsync` (C#)

Parameters:

- `geo` (string, optional): TripAdvisor geo_id of the location, e.g. 15300585 (Muratpasa), 297962 (Antalya), 293969 (Türkiye). Example: `15300585`.
- `ids` (string, optional): comma-separated list of up to 20 geo_ids; when given, overrides `geo` and returns one record per id.
- `max_age` (integer, optional): Serve a stored answer only when it was read at most this many seconds ago (0 to 86400); older, the site is read again. Without it a stored answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is refresh=true. Any other value is 400 invalid_max_age.

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "geo_id": "15300585",
    "name": "Muratpasa",
    "type": "CITY",
    "coordinates": {
      "latitude": 36.886513,
      "longitude": 30.72888
    },
    "url": "https://www.tripadvisor.com/Tourism-g15300585-Muratpasa_Antalya_Turkish_Mediterranean_Coast-Vacations.html",
    "parent_geo_id": "297962",
    "ancestors": [
      {
        "geo_id": "297962",
        "name": "Antalya",
        "type": "MUNICIPALITY",
        "coordinates": {
          "latitude": 36.88372,
          "longitude": 30.70817
        },
        "url": "https://www.tripadvisor.com/Tourism-g297962-Antalya_Turkish_Mediterranean_Coast-Vacations.html"
      }
    ],
    "ancestors_complete": true,
    "pagination": {
      "count": 5,
      "has_more": false,
      "next_cursor": null
    },
    "fetched_at": "2026-11-28T23:55:06.233Z",
    "age": 0
  },
  "cached": null,
  "source": null,
  "fetched_at": "2026-11-25T09:30:00.000Z",
  "age": 0
}
```

</details>

### `GET /hotel-offers`

Live hotel price offers for a location and stay dates: the first 30 hotels in traveler-ranked order.

Prices are nightly, in USD, as the site shows them: the lowest partner offer and the featured partner's offer.

Each successful request uses 5 credits.

An answer is kept up to 6 hours and given again to the same request; `age` (or the `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or `max_age=0` to read the site now.

Methods: `hotel_offers` (Python, Ruby) · `hotelOffers` (JavaScript/TypeScript, PHP, Java) · `HotelOffers` (Go) · `HotelOffersAsync` (C#)

Parameters:

- `geo` (string, optional): TripAdvisor geo_id (from /search), e.g. 187147 for Paris. Example: `187147`.
- `checkInDate` (string, optional): check-in date, YYYY-MM-DD (default: 30 days from today).
- `checkOutDate` (string, optional): check-out date, YYYY-MM-DD (default: check-in + 2 nights).
- `adults` (integer, optional): number of adults. Example: `2`.
- `rooms` (integer, optional): number of rooms. Example: `1`.
- `childrenAges` (string, optional): comma-separated children ages, e.g. 4,9.
- `limit` (integer, optional): Rows in one page, 1 to 200 (default 50).
- `offset` (integer, optional): Rows to skip before the page starts (default 0).
- `fields` (string, optional): Row fields to keep in a list answer, comma separated (at most 50). A dot reaches into an object, or into each object of an array (venue.city). A name no row has is a 400 that lists the fields a row has.
- `cursor` (string, optional): pagination.next_cursor of the previous page, sent with the same other params: the next page of the same stored copy of the list, so a walk never skips or repeats a row when the cache refreshes or the site reorders. A cursor for other params is 400 invalid_cursor; a copy that is gone is 410 cursor_expired (start again without cursor).
- `max_age` (integer, optional): Serve a stored answer only when it was read at most this many seconds ago (0 to 86400); older, the site is read again. Without it a stored answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is refresh=true. Any other value is 400 invalid_max_age.

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "geo_id": "187147",
    "check_in_date": "2026-12-27",
    "check_out_date": "2026-12-29",
    "hotels": [
      {
        "id": "228694",
        "name": "Hôtel Malte - Astotel",
        "url": "https://www.tripadvisor.com/Hotel_Review-g187147-d228694-Reviews-Hotel_Malte_Astotel-Paris_Ile_de_France.html",
        "rating": 4.9,
        "review_count": 4015,
        "lowest_offer": "$319",
        "auction_winner_offer": "$372",
        "award": "BOTB 2026",
        "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/33/44/57/47/breakfast-room.jpg?w=1200&h=-1&s=1",
        "tag": "Vivienne",
        "geo_id": "187147"
      }
    ],
    "pagination": {
      "count": 30,
      "has_more": false,
      "next_cursor": null
    },
    "fetched_at": "2026-11-27T17:54:56.202Z",
    "age": 0
  },
  "cached": null,
  "source": null,
  "pagination": {
    "total": null,
    "limit": null,
    "offset": null,
    "count": null,
    "has_more": null,
    "next_cursor": null
  },
  "fetched_at": "2026-11-25T09:30:00.000Z",
  "age": 0
}
```

</details>

### `GET /hotel-offers-all`

Every booking-site offer Tripadvisor lists for one hotel and stay (the full "View all deals" list), cheapest first.

Also returns the hotel, the stay, whether partners had finished answering and the partners with no availability. free_cancellation is true when the partner shows it, else null. url is Tripadvisor's redirect link to the partner's property page for these dates and guests (url_type tripadvisor_clickout); the partner's own URL is not handed out. Partners shown can vary with the visitor's country.

Each successful request uses 5 credits.

An answer is kept up to 6 hours and given again to the same request; `age` (or the `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or `max_age=0` to read the site now.

Methods: `hotel_offers_all` (Python, Ruby) · `hotelOffersAll` (JavaScript/TypeScript, PHP, Java) · `HotelOffersAll` (Go) · `HotelOffersAllAsync` (C#)

Parameters:

- `hotel_id` (string, optional): Tripadvisor location id of the hotel (the d-number in a Hotel_Review URL, or id from /hotels), e.g. 228694. Example: `228694`.
- `checkin` (string, optional): check-in date, YYYY-MM-DD, today or later (default: 30 days from today).
- `checkout` (string, optional): check-out date, YYYY-MM-DD, after checkin, at most 30 nights (default: checkin + 2 nights).
- `adults` (integer, optional): number of adults (1-16). Example: `2`.
- `rooms` (integer, optional): number of rooms (1-8). Example: `1`.
- `currency` (string, optional): ISO 4217 currency code for the prices, e.g. USD, EUR, GBP. Example: `USD`.
- `max_age` (integer, optional): Serve a stored answer only when it was read at most this many seconds ago (0 to 86400); older, the site is read again. Without it a stored answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is refresh=true. Any other value is 400 invalid_max_age.

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "hotel_id": "228694",
    "name": "Hôtel Malte - Astotel",
    "latitude": 48.867207,
    "longitude": 2.337543,
    "url": "https://www.tripadvisor.com/Hotel_Review-g187147-d228694-Reviews-Hotel_Malte_Astotel-Paris_Ile_de_France.html",
    "checkin": "2026-12-28",
    "checkout": "2026-12-30",
    "nights": 2,
    "adults": 2,
    "rooms": 1,
    "currency": "USD",
    "offers_complete": true,
    "lowest_price_text": "$815",
    "offer_count": 8,
    "unavailable_partners": [
      "Skyscanner"
    ],
    "offers": [
      {
        "partner": "Official Site",
        "partner_code": "WIHP",
        "price_total": 815.3,
        "price_nightly": 407.65,
        "currency": "USD",
        "taxes_included": true,
        "free_cancellation": null,
        "free_cancellation_text": null,
        "no_prepayment": null,
        "is_lowest": true,
        "is_official_site": true,
        "is_member_rate": false,
        "rooms_remaining": null,
        "url": "https://www.tripadvisor.com/Commerce?p=WIHP&src=75162761&geo=228694&from=HotelDateSearch_Hotel_Review&slot=4&matchID=1&oos=0&cnt=9&silo=5848&bucket=908486&nrank=4&crank=4&clt=D&ttype=DesktopMeta&tm=375788293&managed=false&capped=false&gosox=5pm78LDfreSjhlP104tnNoqAM_naTIIIqI9Em2lf-YmNe1I4rXBBjFDD8e85ZuCMqMq-exNAToW_IoFnl6NBTsh6WP-iCpRGrxDTPm0GwYzXIh_ENon3I1pV6SSCtDLRmLMhouJyTbxONi7dmKTEKkQCF5smqQMg8_z6qvpiWRSUVi9zS5bwIPrUqrj1lFDmefT9anKlBzCEeKpQch0gZVy8xqpcx9vL1SNjykqkZLDjPX-g6yxFtV0bP3ywVPPRIv6qVHZVUi6w_KP5Lzu8Cw&priceShown=815.30&pm=AIFS&hac=AVAILABLE&mbl=LOSE&mbldelta=2600&rq=P&rate=353.77&taxesRate=53.88&feesRate=0.00&fees=53.88&cur=USD&adults=2&child_rm_ages=&inDay=28&outDay=30&rdex=RDEX_5e1f902a1b2ed6810742a2e1710c9261&rooms=1&inMonth=12&inYear=2026&outMonth=12&outYear=2026&auid=ab343d44-f29f-4b8f-93ac-23c7a81bba4e&def_d=false&bld=L_2,D_30,G_2,W_1,U_0,C_261228,T_15&bh=true&cs=1e96a5f3333336d27b4225de426e6f75a&ik=55451402964a430d98f4d807ee34c4df&aok=903c2ffd5ef9485784aa6e3b2ccdb22a&tp=HR_MainCommerce&pageLocId=228694",
        "url_type": "tripadvisor_clickout"
      }
    ],
    "pagination": {
      "count": 8,
      "has_more": false,
      "next_cursor": null
    },
    "fetched_at": "2026-11-28T14:38:14.075Z",
    "age": 0
  },
  "cached": null,
  "source": null,
  "fetched_at": "2026-11-25T09:30:00.000Z",
  "age": 0
}
```

</details>

### `GET /hotel-offers-every-hotel`

Live hotel offers for a location and stay dates: every hotel the location lists, in the chosen order, priced in the requested currency.

Sponsored placements are left out. Offer prices are nightly including mandatory fees, and null when no partner has availability. Also returns the site's hotel count for the location and whether partner offers had finished loading.

Each successful request uses 5 credits.

An answer is kept up to 6 hours and given again to the same request; `age` (or the `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or `max_age=0` to read the site now.

Methods: `hotel_offers_every_hotel` (Python, Ruby) · `hotelOffersEveryHotel` (JavaScript/TypeScript, PHP, Java) · `HotelOffersEveryHotel` (Go) · `HotelOffersEveryHotelAsync` (C#)

Parameters:

- `geo` (string, optional): TripAdvisor geo_id (from /search), e.g. 187147 Paris, 60763 New York City. Example: `187147`.
- `checkInDate` (string, optional): check-in date, YYYY-MM-DD, today or later (default: 30 days from today).
- `checkOutDate` (string, optional): check-out date, YYYY-MM-DD, after checkInDate (default: checkInDate + 2 nights).
- `adults` (integer, optional): number of adults (1-16). Example: `2`.
- `rooms` (integer, optional): number of rooms (1-8). Example: `1`.
- `childrenAges` (string, optional): comma-separated children ages 0-17, e.g. 4,9.
- `currency` (string, optional): ISO 4217 currency code for the prices, e.g. USD, EUR, GBP, TRY. Example: `USD`.
- `sort` (string, optional): POPULARITY (traveler ranked), BEST_VALUE, PRICE_LOW_TO_HIGH or DISTANCE (to the city center). One of: `POPULARITY`, `BEST_VALUE`, `PRICE_LOW_TO_HIGH`, `DISTANCE`. Example: `POPULARITY`.
- `max_age` (integer, optional): Serve a stored answer only when it was read at most this many seconds ago (0 to 86400); older, the site is read again. Without it a stored answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is refresh=true. Any other value is 400 invalid_max_age.

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "geo_id": "187147",
    "check_in_date": "2026-12-27",
    "check_out_date": "2026-12-29",
    "adults": 2,
    "rooms": 1,
    "currency": "USD",
    "sort": "POPULARITY",
    "offers_complete": false,
    "total": 3076,
    "hotels": [
      {
        "rank": 1,
        "id": "228694",
        "name": "Hôtel Malte - Astotel",
        "url": "https://www.tripadvisor.com/Hotel_Review-g187147-d228694-Reviews-Hotel_Malte_Astotel-Paris_Ile_de_France.html",
        "rating": 4.9,
        "review_count": 4015,
        "lowest_offer": "$319",
        "auction_winner_offer": "$372",
        "award": "BOTB 2026",
        "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/33/44/57/47/breakfast-room.jpg?w=1200&h=-1&s=1",
        "tag": "Vivienne",
        "geo_id": "187147"
      }
    ],
    "pagination": {
      "count": 3076,
      "has_more": false,
      "next_cursor": null
    },
    "fetched_at": "2026-11-27T17:54:59.896Z",
    "age": 0
  },
  "cached": null,
  "source": null,
  "fetched_at": "2026-11-25T09:30:00.000Z",
  "age": 0
}
```

</details>

### `GET /hotels`

Hotels and other lodging in a location, 30 per page in traveler-ranked order.

Sponsored placements are left out. The price is a typical undated USD nightly price band. Also returns the total number of hotels the location holds.

Each successful request uses 5 credits.

An answer is kept up to 6 hours and given again to the same request; `age` (or the `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or `max_age=0` to read the site now.

Methods: `hotels` (Python, JavaScript/TypeScript, PHP, Ruby, Java) · `Hotels` (Go) · `HotelsAsync` (C#)

Parameters:

- `geo` (string, optional): TripAdvisor geo_id of the city, region or country (from /search), e.g. 187147 for Paris. Example: `187147`.
- `page` (integer, optional): 1-based page of 30 results (page N holds ranks 30*(N-1)+1 to 30*N). Example: `1`.
- `limit` (integer, optional): Rows in one page, 1 to 200 (default 50).
- `offset` (integer, optional): Rows to skip before the page starts (default 0).
- `fields` (string, optional): Row fields to keep in a list answer, comma separated (at most 50). A dot reaches into an object, or into each object of an array (venue.city). A name no row has is a 400 that lists the fields a row has.
- `cursor` (string, optional): pagination.next_cursor of the previous page, sent with the same other params: the next page of the same stored copy of the list, so a walk never skips or repeats a row when the cache refreshes or the site reorders. A cursor for other params is 400 invalid_cursor; a copy that is gone is 410 cursor_expired (start again without cursor).
- `max_age` (integer, optional): Serve a stored answer only when it was read at most this many seconds ago (0 to 86400); older, the site is read again. Without it a stored answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is refresh=true. Any other value is 400 invalid_max_age.

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "location": {
      "geo_id": "187147",
      "name": "Paris",
      "country": "France",
      "region": null,
      "city": "Paris",
      "coordinates": {
        "latitude": 48.857037,
        "longitude": 2.349401
      },
      "breadcrumbs": [
        null
      ]
    },
    "total": 3076,
    "hotels": [
      {
        "rank": 1,
        "id": "228694",
        "name": "Hôtel Malte - Astotel",
        "url": "https://www.tripadvisor.com/Hotel_Review-g187147-d228694-Reviews-Hotel_Malte_Astotel-Paris_Ile_de_France.html",
        "rating": 4.9,
        "review_count": 4015,
        "price_range": "$202+",
        "price_min": 202,
        "price_max": null,
        "ranking_position": 1,
        "ranking_string": "#1 of 1,897 hotels in Paris",
        "accommodation_type": "Hotel",
        "phone": "+33 1 44 58 94 94",
        "address": {
          "street": "63 Rue De Richelieu",
          "locality": "Paris",
          "region": null,
          "country": "France",
          "postal_code": "75002"
        },
        "coordinates": {
          "latitude": 48.867207,
          "longitude": 2.337543
        },
        "neighborhood": "Vivienne",
        "amenities": [
          "Air conditioning"
        ],
        "award": "BOTB 2026",
        "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/33/44/57/47/breakfast-room.jpg?w=1200&h=-1&s=1",
        "geo_id": "187147"
      }
    ],
    "pagination": {
      "count": 30,
      "has_more": true,
      "next_cursor": "WzEsImEwMGI5NzRkIixudWxsLDAseyJwYWdlIjoyfV0"
    },
    "fetched_at": "2026-11-27T17:55:00.804Z",
    "age": 0
  },
  "cached": null,
  "source": null,
  "pagination": {
    "total": null,
    "limit": null,
    "offset": null,
    "count": null,
    "has_more": null,
    "next_cursor": null
  },
  "fetched_at": "2026-11-25T09:30:00.000Z",
  "age": 0
}
```

</details>

### `GET /hotels-all`

Up to the first 1000 hotels of a location in one call, in traveler-ranked order.

Same rows as /hotels, sponsored placements left out. The location's total hotel count is returned too and may exceed the rows returned.

Each successful request uses 5 credits.

An answer is kept up to 6 hours and given again to the same request; `age` (or the `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or `max_age=0` to read the site now.

Methods: `hotels_all` (Python, Ruby) · `hotelsAll` (JavaScript/TypeScript, PHP, Java) · `HotelsAll` (Go) · `HotelsAllAsync` (C#)

Parameters:

- `geo` (string, optional): TripAdvisor geo_id of the city, region or country (from /search), e.g. 187147 for Paris. Example: `187147`.
- `limit` (integer, optional): Rows in one page, 1 to 1000 (default 100).
- `offset` (integer, optional): Rows to skip before the page starts (default 0).
- `fields` (string, optional): Row fields to keep in a list answer, comma separated (at most 50). A dot reaches into an object, or into each object of an array (venue.city). A name no row has is a 400 that lists the fields a row has.
- `cursor` (string, optional): pagination.next_cursor of the previous page, sent with the same other params: the next page of the same stored copy of the list, so a walk never skips or repeats a row when the cache refreshes or the site reorders. A cursor for other params is 400 invalid_cursor; a copy that is gone is 410 cursor_expired (start again without cursor).
- `max_age` (integer, optional): Serve a stored answer only when it was read at most this many seconds ago (0 to 86400); older, the site is read again. Without it a stored answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is refresh=true. Any other value is 400 invalid_max_age.

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "location": {
      "geo_id": "187147",
      "name": "Paris",
      "country": "France",
      "region": null,
      "city": "Paris",
      "coordinates": {
        "latitude": 48.857037,
        "longitude": 2.349401
      },
      "breadcrumbs": [
        null
      ]
    },
    "total": 3076,
    "hotels": [
      {
        "rank": 1,
        "id": "228694",
        "name": "Hôtel Malte - Astotel",
        "url": "https://www.tripadvisor.com/Hotel_Review-g187147-d228694-Reviews-Hotel_Malte_Astotel-Paris_Ile_de_France.html",
        "rating": 4.9,
        "review_count": 4015,
        "price_range": "$202+",
        "price_min": 202,
        "price_max": null,
        "ranking_position": 1,
        "ranking_string": "#1 of 1,897 hotels in Paris",
        "accommodation_type": "Hotel",
        "phone": "+33 1 44 58 94 94",
        "address": {
          "street": "63 Rue De Richelieu",
          "locality": "Paris",
          "region": null,
          "country": "France",
          "postal_code": "75002"
        },
        "coordinates": {
          "latitude": 48.867207,
          "longitude": 2.337543
        },
        "neighborhood": "Vivienne",
        "amenities": [
          "Air conditioning"
        ],
        "award": "BOTB 2026",
        "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/33/44/57/47/breakfast-room.jpg?w=1200&h=-1&s=1",
        "geo_id": "187147"
      }
    ],
    "pagination": {
      "count": 1000,
      "has_more": false,
      "next_cursor": null
    },
    "fetched_at": "2026-11-27T17:55:03.475Z",
    "age": 0
  },
  "cached": null,
  "source": null,
  "pagination": {
    "total": null,
    "limit": null,
    "offset": null,
    "count": null,
    "has_more": null,
    "next_cursor": null
  },
  "fetched_at": "2026-11-25T09:30:00.000Z",
  "age": 0
}
```

</details>

### `GET /photos`

The first 100 photos of one place (hotel, restaurant or attraction) in gallery order.

Also returns the place's total photo count. Each photo says who supplied it (TRAVELER, OWNER, MANAGEMENT, ...).

Each successful request uses 5 credits.

An answer is kept up to 6 hours and given again to the same request; `age` (or the `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or `max_age=0` to read the site now.

Methods: `photos` (Python, JavaScript/TypeScript, PHP, Ruby, Java) · `Photos` (Go) · `PhotosAsync` (C#)

Parameters:

- `id` (string, optional): TripAdvisor place id (the id the list endpoints return, the d<id> in a place URL), e.g. 294555. Example: `294555`.
- `limit` (integer, optional): Rows in one page, 1 to 30 (default 10).
- `offset` (integer, optional): Rows to skip before the page starts (default 0).
- `fields` (string, optional): Row fields to keep in a list answer, comma separated (at most 50). A dot reaches into an object, or into each object of an array (venue.city). A name no row has is a 400 that lists the fields a row has.
- `cursor` (string, optional): pagination.next_cursor of the previous page, sent with the same other params: the next page of the same stored copy of the list, so a walk never skips or repeats a row when the cache refreshes or the site reorders. A cursor for other params is 400 invalid_cursor; a copy that is gone is 410 cursor_expired (start again without cursor).
- `max_age` (integer, optional): Serve a stored answer only when it was read at most this many seconds ago (0 to 86400); older, the site is read again. Without it a stored answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is refresh=true. Any other value is 400 invalid_max_age.

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "id": "294555",
    "total": 17804,
    "photos": [
      {
        "id": "205139165",
        "url": "https://media-cdn.tripadvisor.com/media/photo-o/0c/3a/2c/dd/istanbul-36h-basilica.jpg",
        "max_width": 1280,
        "max_height": 800,
        "caption": null,
        "attribution": {
          "author": "silvy135",
          "author_url": "https://www.tripadvisor.com/Profile/silvy135",
          "source": "TRAVELER"
        },
        "uploaded_at": "2016-07-25T15:38:08.879Z"
      }
    ],
    "pagination": {
      "count": 100,
      "has_more": false,
      "next_cursor": null
    },
    "fetched_at": "2026-11-27T17:55:03.999Z",
    "age": 0
  },
  "cached": null,
  "source": null,
  "pagination": {
    "total": null,
    "limit": null,
    "offset": null,
    "count": null,
    "has_more": null,
    "next_cursor": null
  },
  "fetched_at": "2026-11-25T09:30:00.000Z",
  "age": 0
}
```

</details>

### `GET /photos-gallery`

The photo gallery of one place (hotel, restaurant or attraction), up to 100 photos in gallery order.

Also returns the place's total photo count. Each photo says who supplied it (TRAVELER, OWNER, MANAGEMENT, ...).

Each successful request uses 5 credits.

An answer is kept up to 6 hours and given again to the same request; `age` (or the `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or `max_age=0` to read the site now.

Methods: `photos_gallery` (Python, Ruby) · `photosGallery` (JavaScript/TypeScript, PHP, Java) · `PhotosGallery` (Go) · `PhotosGalleryAsync` (C#)

Parameters:

- `id` (string, optional): TripAdvisor place id (the id the list endpoints return, the d<id> in a place URL), e.g. 250927. Example: `250927`.
- `max_age` (integer, optional): Serve a stored answer only when it was read at most this many seconds ago (0 to 86400); older, the site is read again. Without it a stored answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is refresh=true. Any other value is 400 invalid_max_age.

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "id": "250927",
    "total": 673,
    "photos": [
      {
        "id": "726681087",
        "url": "https://media-cdn.tripadvisor.com/media/photo-w/2b/50/45/ff/caption.jpg",
        "max_width": 1024,
        "max_height": 1365,
        "caption": null,
        "attribution": {
          "author": "luca m",
          "author_url": "https://www.tripadvisor.com/Profile/A5721TFlucam",
          "source": "TRAVELER"
        },
        "uploaded_at": "2024-01-28T20:01:20Z"
      }
    ],
    "pagination": {
      "count": 100,
      "has_more": false,
      "next_cursor": null
    },
    "fetched_at": "2026-11-27T17:55:04.447Z",
    "age": 0
  },
  "cached": null,
  "source": null,
  "fetched_at": "2026-11-25T09:30:00.000Z",
  "age": 0
}
```

</details>

### `GET /place`

Full detail for one place (hotel, restaurant or attraction), for any place id.

Amenities are given for hotels and cuisines for restaurants.

Each successful request uses 5 credits.

An answer is kept up to 6 hours and given again to the same request; `age` (or the `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or `max_age=0` to read the site now.

Methods: `place` (Python, JavaScript/TypeScript, PHP, Ruby, Java) · `Place` (Go) · `PlaceAsync` (C#)

Parameters:

- `id` (string, optional): TripAdvisor place id (the id field of a list row, the d<id> in a place URL), e.g. 250927. Example: `250927`.
- `geo` (string, optional): geo_id of the city the place belongs to (the geo_id of a list row), e.g. 187147; used to locate the place's list row when its own page does not say. Example: `187147`.
- `type` (string, optional): hotel, restaurant or attraction; the place's real type wins when they differ. One of: `hotel`, `restaurant`, `attraction`. Example: `hotel`.
- `max_age` (integer, optional): Serve a stored answer only when it was read at most this many seconds ago (0 to 86400); older, the site is read again. Without it a stored answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is refresh=true. Any other value is 400 invalid_max_age.

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "id": "250927",
    "type": "hotel",
    "name": "Hotel Europe Saint Severin",
    "rating": 4.5,
    "review_count": 3270,
    "ranking_position": 432,
    "ranking_denominator": 1897,
    "ranking_category": "hotels in Paris",
    "price_range": "$133+",
    "description": "Charming hotel in the Latin Quarter near Notre Dame and the Seine. Features cozy, clean rooms, some with balconies and great views. Surrounded by restaurants, cafes, and easy access to public transport.",
    "photo_count": 673,
    "phone": "+33 1 46 34 05 70",
    "address": {
      "street": "38-40 Rue Saint Severin",
      "locality": "Paris",
      "region": null,
      "country": "France",
      "postal_code": "75005"
    },
    "coordinates": {
      "latitude": 48.852753,
      "longitude": 2.344314
    },
    "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/2b/50/45/ff/caption.jpg?w=1200&h=-1&s=1",
    "url": "https://www.tripadvisor.com/Hotel_Review-g187147-d250927-Reviews-Hotel_Europe_Saint_Severin-Paris_Ile_de_France.html",
    "cuisines": null,
    "amenities": [
      "Restaurant"
    ],
    "opening_hours": null,
    "category": "LodgingBusiness",
    "source": "list",
    "fetched_at": "2026-11-27T17:55:05.356Z",
    "age": 0
  },
  "cached": null,
  "source": null,
  "fetched_at": "2026-11-25T09:30:00.000Z",
  "age": 0
}
```

</details>

### `GET /places-batch`

Full detail for up to 50 places in one call, one record per id in the order given.

An id that fails gives {id, error:{code, message}} instead of a record (codes: invalid_id, not_found, not_a_place, upstream_error).

Each successful request uses 5 credits.

An answer is kept up to 6 hours and given again to the same request; `age` (or the `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or `max_age=0` to read the site now.

Methods: `places_batch` (Python, Ruby) · `placesBatch` (JavaScript/TypeScript, PHP, Java) · `PlacesBatch` (Go) · `PlacesBatchAsync` (C#)

Parameters:

- `ids` (string, optional): comma list of up to 50 TripAdvisor place ids (hotels, restaurants or attractions from any list endpoint). Example: `188757,250927,294555`.
- `photos` (integer, optional): photos per place, 0 to 20 (0 leaves them out). Example: `5`.
- `limit` (integer, optional): Rows in one page, 1 to 50 (default 50).
- `offset` (integer, optional): Rows to skip before the page starts (default 0).
- `fields` (string, optional): Row fields to keep in a list answer, comma separated (at most 50). A dot reaches into an object, or into each object of an array (venue.city). A name no row has is a 400 that lists the fields a row has.
- `cursor` (string, optional): pagination.next_cursor of the previous page, sent with the same other params: the next page of the same stored copy of the list, so a walk never skips or repeats a row when the cache refreshes or the site reorders. A cursor for other params is 400 invalid_cursor; a copy that is gone is 410 cursor_expired (start again without cursor).
- `max_age` (integer, optional): Serve a stored answer only when it was read at most this many seconds ago (0 to 86400); older, the site is read again. Without it a stored answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is refresh=true. Any other value is 400 invalid_max_age.

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "requested": 3,
    "found": 3,
    "places": [
      {
        "id": "188757",
        "type": "attraction",
        "name": "Louvre Museum",
        "geo_id": "187147",
        "rating": 4.6,
        "review_count": 104686,
        "ranking_position": 17,
        "ranking_denominator": 4355,
        "ranking_category": "things to do in Paris",
        "price_range": null,
        "description": "As one of the largest, oldest, and grandest museums in the world, the Louvre hosts a treasure trove of artworks spanning diverse cultures and periods of history. Marvel at the museum’s greatest hits: the Mona Lisa, the Venus de Milo, Winged Victory, and stunning collections of prized paintings and Greek and Roman statues. It’s not possible to see all of the museum in one visit, so be inspired to return for your next trip to Paris. Buy timed-entry tickets online to skip the lines as the museum is usually packed. You can also join a guided tour to enjoy a curated experience organized and led by an expert. – Tripadvisor",
        "photo_count": 87372,
        "phone": "+33 1 40 20 53 17",
        "website": "http://www.louvre.fr",
        "address": {
          "street": "99 Rue de Rivoli",
          "locality": "Paris",
          "region": null,
          "country": "FR",
          "postal_code": "75001"
        },
        "coordinates": {
          "latitude": 48.861,
          "longitude": 2.335833
        },
        "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/22/4f/70/dc/cour-napoleon-et-pyramide.jpg?w=1200&h=-1&s=1",
        "url": "https://www.tripadvisor.com/Attraction_Review-g187147-d188757-Reviews-Louvre_Museum-Paris_Ile_de_France.html",
        "categories": [
          "Sights & Landmarks"
        ],
        "cuisines": null,
        "amenities": null,
        "opening_hours": [
          "Monday 09:00-18:00"
        ],
        "category": "Sights & Landmarks",
        "source": "detail",
        "photos": [
          {
            "id": "575631580",
            "url": "https://media-cdn.tripadvisor.com/media/photo-o/22/4f/70/dc/cour-napoleon-et-pyramide.jpg",
            "max_width": 1200,
            "max_height": 801,
            "caption": "Cour Napoléon et pyramide © I.M. Pei Musée du Louvre © Musée du Louvre, dist. RMN - Grand Palais Olivier Ouadah",
            "attribution": {
              "author": "Musée du Louvre",
              "author_url": "https://www.tripadvisor.com/Profile/museelouvre",
              "source": "OWNER"
            },
            "uploaded_at": "2022-03-04T15:38:46.404Z"
          }
        ]
      }
    ],
    "pagination": {
      "count": 3,
      "has_more": false,
      "next_cursor": null
    },
    "fetched_at": "2026-11-27T17:55:07.230Z",
    "age": 0
  },
  "cached": null,
  "source": null,
  "pagination": {
    "total": null,
    "limit": null,
    "offset": null,
    "count": null,
    "has_more": null,
    "next_cursor": null
  },
  "fetched_at": "2026-11-25T09:30:00.000Z",
  "age": 0
}
```

</details>

### `GET /places-batch-sourced`

Full detail for up to 50 places in one call, like /places-batch, with where each place's coordinates came from.

coordinates.source is place_page (the place's own page) or city_centre (the centre of its city, for tours and places the site never pinned). coordinates.precise is true only for place_page.

Each successful request uses 5 credits.

An answer is kept up to 6 hours and given again to the same request; `age` (or the `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or `max_age=0` to read the site now.

Methods: `places_batch_sourced` (Python, Ruby) · `placesBatchSourced` (JavaScript/TypeScript, PHP, Java) · `PlacesBatchSourced` (Go) · `PlacesBatchSourcedAsync` (C#)

Parameters:

- `ids` (string, optional): comma list of up to 50 TripAdvisor place ids (hotels, restaurants or attractions from any list endpoint). Example: `188757,250927,11447589`.
- `photos` (integer, optional): photos per place, 0 to 20 (0 leaves them out). Example: `5`.
- `max_age` (integer, optional): Serve a stored answer only when it was read at most this many seconds ago (0 to 86400); older, the site is read again. Without it a stored answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is refresh=true. Any other value is 400 invalid_max_age.

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "requested": 3,
    "found": 3,
    "places": [
      {
        "id": "188757",
        "type": "attraction",
        "name": "Louvre Museum",
        "geo_id": "187147",
        "rating": 4.6,
        "review_count": 104686,
        "ranking_position": 17,
        "ranking_denominator": 4355,
        "ranking_category": "things to do in Paris",
        "price_range": null,
        "description": "As one of the largest, oldest, and grandest museums in the world, the Louvre hosts a treasure trove of artworks spanning diverse cultures and periods of history. Marvel at the museum’s greatest hits: the Mona Lisa, the Venus de Milo, Winged Victory, and stunning collections of prized paintings and Greek and Roman statues. It’s not possible to see all of the museum in one visit, so be inspired to return for your next trip to Paris. Buy timed-entry tickets online to skip the lines as the museum is usually packed. You can also join a guided tour to enjoy a curated experience organized and led by an expert. – Tripadvisor",
        "photo_count": 87372,
        "phone": "+33 1 40 20 53 17",
        "website": "http://www.louvre.fr",
        "address": {
          "street": "99 Rue de Rivoli",
          "locality": "Paris",
          "region": null,
          "country": "FR",
          "postal_code": "75001"
        },
        "coordinates": {
          "latitude": 48.861,
          "longitude": 2.335833,
          "source": "place_page",
          "precise": true
        },
        "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/22/4f/70/dc/cour-napoleon-et-pyramide.jpg?w=1200&h=-1&s=1",
        "url": "https://www.tripadvisor.com/Attraction_Review-g187147-d188757-Reviews-Louvre_Museum-Paris_Ile_de_France.html",
        "categories": [
          "Sights & Landmarks"
        ],
        "cuisines": null,
        "amenities": null,
        "opening_hours": [
          "Monday 09:00-18:00"
        ],
        "category": "Sights & Landmarks",
        "source": "detail",
        "photos": [
          {
            "id": "575631580",
            "url": "https://media-cdn.tripadvisor.com/media/photo-o/22/4f/70/dc/cour-napoleon-et-pyramide.jpg",
            "max_width": 1200,
            "max_height": 801,
            "caption": "Cour Napoléon et pyramide © I.M. Pei Musée du Louvre © Musée du Louvre, dist. RMN - Grand Palais Olivier Ouadah",
            "attribution": {
              "author": "Musée du Louvre",
              "author_url": "https://www.tripadvisor.com/Profile/museelouvre",
              "source": "OWNER"
            },
            "uploaded_at": "2022-03-04T15:38:46.404Z"
          }
        ]
      }
    ],
    "pagination": {
      "count": 3,
      "has_more": false,
      "next_cursor": null
    },
    "fetched_at": "2026-11-27T17:55:09.395Z",
    "age": 0
  },
  "cached": null,
  "source": null,
  "fetched_at": "2026-11-25T09:30:00.000Z",
  "age": 0
}
```

</details>

### `GET /places-in-area`

Attractions, restaurants or hotels inside a map box, in the site's order.

Returns up to 750 attractions or restaurants and up to 100 hotels. Also returns how many places the box holds and whether the site capped that count (750 for attractions and restaurants): zoom in for the rest.

Each successful request uses 5 credits.

An answer is kept up to 6 hours and given again to the same request; `age` (or the `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or `max_age=0` to read the site now.

Methods: `places_in_area` (Python, Ruby) · `placesInArea` (JavaScript/TypeScript, PHP, Java) · `PlacesInArea` (Go) · `PlacesInAreaAsync` (C#)

Parameters:

- `north` (number, optional): northern edge, latitude in decimal degrees (-90 to 90, above south). Example: `48.87`.
- `south` (number, optional): southern edge, latitude in decimal degrees (-90 to 90). Example: `48.85`.
- `east` (number, optional): eastern edge, longitude in decimal degrees (-180 to 180, above west; split a box that crosses the 180th meridian). Example: `2.36`.
- `west` (number, optional): western edge, longitude in decimal degrees (-180 to 180). Example: `2.33`.
- `type` (string, optional): attractions, restaurants or hotels. One of: `attractions`, `restaurants`, `hotels`. Example: `attractions`.
- `limit` (integer, optional): Rows in one page, 1 to 100 (default 50).
- `offset` (integer, optional): Rows to skip before the page starts (default 0).
- `fields` (string, optional): Row fields to keep in a list answer, comma separated (at most 50). A dot reaches into an object, or into each object of an array (venue.city). A name no row has is a 400 that lists the fields a row has.
- `cursor` (string, optional): pagination.next_cursor of the previous page, sent with the same other params: the next page of the same stored copy of the list, so a walk never skips or repeats a row when the cache refreshes or the site reorders. A cursor for other params is 400 invalid_cursor; a copy that is gone is 410 cursor_expired (start again without cursor).
- `max_age` (integer, optional): Serve a stored answer only when it was read at most this many seconds ago (0 to 86400); older, the site is read again. Without it a stored answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is refresh=true. Any other value is 400 invalid_max_age.

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "box": {
      "north": 48.87,
      "south": 48.85,
      "east": 2.36,
      "west": 2.33
    },
    "type": "attractions",
    "total": 750,
    "capped": true,
    "places": [
      {
        "id": "189683",
        "name": "The Seine",
        "type": "attraction",
        "geo_id": "187147",
        "url": "https://www.tripadvisor.com/Attraction_Review-g187147-d189683-Reviews-The_Seine-Paris_Ile_de_France.html",
        "coordinates": {
          "latitude": 48.858776,
          "longitude": 2.335496
        },
        "rating": 4.6,
        "review_count": 25847,
        "ranking_position": null,
        "ranking_total": null,
        "ranking_string": null,
        "price_level": null,
        "categories": [
          {
            "id": 11031,
            "name": "Nature & Parks"
          }
        ],
        "award": "COE 2026",
        "website": null,
        "phone": null,
        "opening_hours": null,
        "address": {
          "street": null,
          "locality": null,
          "region": null,
          "country": null,
          "postal_code": null,
          "full": null
        },
        "locality": null,
        "thumbnail": null
      }
    ],
    "pagination": {
      "count": 750,
      "has_more": false,
      "next_cursor": null
    },
    "fetched_at": "2026-11-27T17:55:09.933Z",
    "age": 0
  },
  "cached": null,
  "source": null,
  "pagination": {
    "total": null,
    "limit": null,
    "offset": null,
    "count": null,
    "has_more": null,
    "next_cursor": null
  },
  "fetched_at": "2026-11-25T09:30:00.000Z",
  "age": 0
}
```

</details>

### `GET /restaurants`

Restaurants in a location, 30 per page in highest-rated order.

Also returns the total number of restaurants the location lists.

Each successful request uses 5 credits.

An answer is kept up to 6 hours and given again to the same request; `age` (or the `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or `max_age=0` to read the site now.

Methods: `restaurants` (Python, JavaScript/TypeScript, PHP, Ruby, Java) · `Restaurants` (Go) · `RestaurantsAsync` (C#)

Parameters:

- `geo` (string, optional): TripAdvisor geo_id of a city (from /search), e.g. 187147 for Paris. Example: `187147`.
- `page` (integer, optional): 1-based page of 30 results (page N holds ranks 30*(N-1)+1 to 30*N). Example: `1`.
- `limit` (integer, optional): Rows in one page, 1 to 200 (default 50).
- `offset` (integer, optional): Rows to skip before the page starts (default 0).
- `fields` (string, optional): Row fields to keep in a list answer, comma separated (at most 50). A dot reaches into an object, or into each object of an array (venue.city). A name no row has is a 400 that lists the fields a row has.
- `cursor` (string, optional): pagination.next_cursor of the previous page, sent with the same other params: the next page of the same stored copy of the list, so a walk never skips or repeats a row when the cache refreshes or the site reorders. A cursor for other params is 400 invalid_cursor; a copy that is gone is 410 cursor_expired (start again without cursor).
- `max_age` (integer, optional): Serve a stored answer only when it was read at most this many seconds ago (0 to 86400); older, the site is read again. Without it a stored answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is refresh=true. Any other value is 400 invalid_max_age.

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "location": {
      "geo_id": "187147",
      "name": "Paris",
      "country": "France",
      "region": null,
      "city": "Paris",
      "coordinates": null,
      "breadcrumbs": [
        null
      ]
    },
    "total": 10000,
    "restaurants": [
      {
        "rank": 1,
        "id": "34162331",
        "name": "Pizzeria Arrivederci (4ème)",
        "url": "https://www.tripadvisor.com/Restaurant_Review-g187147-d34162331-Reviews-Pizzeria_Arrivederci_4eme-Paris_Ile_de_France.html",
        "rating": 4.9,
        "review_count": 791,
        "price_range": "$$ - $$$",
        "cuisine": [
          "Italian"
        ],
        "phone": "+33 9 82 42 39 12",
        "address": {
          "street": "2 Boulevard Morland, 75004 Paris France",
          "locality": "Paris",
          "region": null,
          "country": "France",
          "postal_code": "75004"
        },
        "coordinates": {
          "latitude": 48.84775,
          "longitude": 2.365469
        },
        "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/34/e9/39/43/sinfonia.jpg?w=1200&h=-1&s=1",
        "accepts_reservations": true,
        "geo_id": "187147"
      }
    ],
    "pagination": {
      "count": 30,
      "has_more": true,
      "next_cursor": "WzEsIjYzYzhhY2QyIixudWxsLDAseyJwYWdlIjoyfV0"
    },
    "fetched_at": "2026-11-27T17:55:10.452Z",
    "age": 0
  },
  "cached": null,
  "source": null,
  "pagination": {
    "total": null,
    "limit": null,
    "offset": null,
    "count": null,
    "has_more": null,
    "next_cursor": null
  },
  "fetched_at": "2026-11-25T09:30:00.000Z",
  "age": 0
}
```

</details>

### `GET /restaurants-filtered`

Restaurants in a location, 30 per page in highest-rated order, optionally filtered by cuisine and price range.

Opening hours come per day (mon..sun) as lists of {open, close} slots in HH:MM, empty when closed. Also returns the total matching count, whether a next page exists and the cuisines and price ranges the location offers with their counts.

Each successful request uses 5 credits.

An answer is kept up to 6 hours and given again to the same request; `age` (or the `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or `max_age=0` to read the site now.

Methods: `restaurants_filtered` (Python, Ruby) · `restaurantsFiltered` (JavaScript/TypeScript, PHP, Java) · `RestaurantsFiltered` (Go) · `RestaurantsFilteredAsync` (C#)

Parameters:

- `geo` (string, optional): TripAdvisor geo_id of a city (from /search), e.g. 293974 for Istanbul. Example: `293974`.
- `page` (integer, optional): 1-based page of 30 (page N returns ranks 30*(N-1)+1 to 30*N). Example: `1`.
- `cuisine` (string, optional): optional cuisine name or id (e.g. Seafood or 10643, Turkish or 10663, Italian or 4617); comma-separate several to match any of them.
- `price` (string, optional): optional price range: cheap (Cheap Eats), mid (Mid-range) or fine (Fine Dining); comma-separate several, e.g. cheap,mid.
- `max_age` (integer, optional): Serve a stored answer only when it was read at most this many seconds ago (0 to 86400); older, the site is read again. Without it a stored answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is refresh=true. Any other value is 400 invalid_max_age.

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "location": {
      "geo_id": "293974",
      "name": "Istanbul",
      "country": "Türkiye",
      "region": null,
      "city": "Istanbul",
      "coordinates": null,
      "breadcrumbs": [
        null
      ]
    },
    "page": 1,
    "page_size": 30,
    "filters": {
      "cuisine": [
        null
      ],
      "price": [
        null
      ]
    },
    "total": 10000,
    "has_next_page": true,
    "available_cuisines": [
      {
        "id": "10663",
        "name": "Turkish",
        "count": 6861
      }
    ],
    "available_price_ranges": [
      {
        "id": "10953",
        "name": "Cheap Eats",
        "count": 1413
      }
    ],
    "restaurants": [
      {
        "rank": 1,
        "id": "27124882",
        "name": "Mar Kebab House Restaurant ",
        "url": "https://www.tripadvisor.com/Restaurant_Review-g293974-d27124882-Reviews-Mar_Kebab_House_Restaurant-Istanbul.html",
        "rating": 5,
        "review_count": 1290,
        "price_range": "$$ - $$$",
        "cuisine": [
          "Barbecue"
        ],
        "phone": "+90 533 221 11 20",
        "address": {
          "street": "Emin Sinan Mah. Piyer Loti Cd Hülya Apt No: 45 İç Kapı No: 1, Istanbul 34126 Türkiye",
          "locality": "Istanbul",
          "region": null,
          "country": "Türkiye",
          "postal_code": "34126"
        },
        "coordinates": {
          "latitude": 41.00636,
          "longitude": 28.969688
        },
        "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/2b/c7/aa/2a/caption.jpg?w=1200&h=-1&s=1",
        "accepts_reservations": true,
        "opening_hours": {
          "mon": [
            {
              "open": "10:00",
              "close": "02:00"
            }
          ],
          "tue": [
            {
              "open": "10:00",
              "close": "02:00"
            }
          ],
          "wed": [
            {
              "open": "10:00",
              "close": "02:00"
            }
          ],
          "thu": [
            {
              "open": "10:00",
              "close": "02:00"
            }
          ],
          "fri": [
            {
              "open": "10:00",
              "close": "02:00"
            }
          ],
          "sat": [
            {
              "open": "10:00",
              "close": "02:00"
            }
          ],
          "sun": [
            {
              "open": "10:00",
              "close": "02:00"
            }
          ]
        },
        "geo_id": "293974"
      }
    ],
    "fetched_at": "2026-11-27T17:55:10.971Z",
    "age": 0
  },
  "cached": null,
  "source": null,
  "fetched_at": "2026-11-25T09:30:00.000Z",
  "age": 0
}
```

</details>

### `GET /reviews`

Traveler reviews of one place (hotel, restaurant or attraction), newest first, 15 per page.

The stay or visit date is given as the last day of the month the site shows.

Each successful request uses 5 credits.

An answer is kept up to 6 hours and given again to the same request; `age` (or the `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or `max_age=0` to read the site now.

Methods: `reviews` (Python, JavaScript/TypeScript, PHP, Ruby, Java) · `Reviews` (Go) · `ReviewsAsync` (C#)

Parameters:

- `id` (string, optional): TripAdvisor place id (the id from a list endpoint, the d<id> in a place URL), e.g. 250927. Example: `250927`.
- `geo` (string, optional): optional geo_id of the place; when given it must be numeric (reviews are looked up by id).
- `type` (string, optional): optional place type (hotel, restaurant or attraction); reviews are looked up by id alone.
- `page` (integer, optional): 1-based page of 15 reviews. Example: `1`.
- `limit` (integer, optional): Rows in one page, 1 to 200 (default 50).
- `offset` (integer, optional): Rows to skip before the page starts (default 0).
- `fields` (string, optional): Row fields to keep in a list answer, comma separated (at most 50). A dot reaches into an object, or into each object of an array (venue.city). A name no row has is a 400 that lists the fields a row has.
- `cursor` (string, optional): pagination.next_cursor of the previous page, sent with the same other params: the next page of the same stored copy of the list, so a walk never skips or repeats a row when the cache refreshes or the site reorders. A cursor for other params is 400 invalid_cursor; a copy that is gone is 410 cursor_expired (start again without cursor).
- `max_age` (integer, optional): Serve a stored answer only when it was read at most this many seconds ago (0 to 86400); older, the site is read again. Without it a stored answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is refresh=true. Any other value is 400 invalid_max_age.

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "reviews": [
      {
        "id": "1086112263",
        "rating": 4,
        "title": "Excellent location",
        "text": "My husband and I stayed at Hotel Europe Saint Séverin for 6 nights in November. We booked a premium room since it was  offering more space according to the website and since my husband’s height is 6'4\", the room size and the configuration are important for us, especially for an extended stay.\nIt was not mentioned on the hotel website  that the Premium Rooms have attic-style mansard ceilings with steeply sloped walls.\nOur room was on the upper floor with sharply angled ceilings that significantly reduced the usable space. We had to place brightly colored sticky notes on several areas as a reminder to avoid bumping our heads into the sloppy walls. The room configuration should be disclosed during booking.\n\nAside from this concern, our stay was comfortable. Daily cleaning and regular changes of bedding and towels kept the room fresh throughout our visit.\nThe location is the hotel's greatest asset. We walked almost everywhere, including the Grand Palais, Palais-Royal, Le Marais, and the Bourse de Commerce, which eliminated the need for public transportation.\nThe buffet breakfast was adequate with standard choices. \n\nOverall, Hotel Europe Saint Séverin offers a comfortable stay in an excellent location.",
        "published_date": "2026-11-20",
        "stay_date": "2026-11-30",
        "trip_type": "COUPLES",
        "username": "Olga R",
        "helpful_votes": 0,
        "owner_response": "Thank you very much for sharing your experience. We are delighted that you enjoyed our central location, the comfort of your stay and the quality of our housekeeping service.\n\nWe sincerely regret that the room configuration did not fully meet your expectations, and we appreciate your feedback regarding the sloped ceilings. Your comments will help us improve the information provided to our future guests.\n\nWe hope to have the pleasure of welcoming you back to Paris!\n\nKind regards,\nThe Hotel Europe Saint Séverin Team"
      }
    ],
    "pagination": {
      "count": 15,
      "has_more": true,
      "next_cursor": "WzEsIjAzMjgwODUwIixudWxsLDAseyJwYWdlIjoyfV0"
    },
    "fetched_at": "2026-11-27T17:55:11.314Z",
    "age": 0
  },
  "cached": null,
  "source": null,
  "pagination": {
    "total": null,
    "limit": null,
    "offset": null,
    "count": null,
    "has_more": null,
    "next_cursor": null
  },
  "fetched_at": "2026-11-25T09:30:00.000Z",
  "age": 0
}
```

</details>

### `GET /search`

Resolve a place name to its 4 best-matching TripAdvisor geo locations (cities, regions, countries), best first: geo_id, name, type, parent, coordinates and URL.

Each successful request uses 5 credits.

An answer is kept up to 6 hours and given again to the same request; `age` (or the `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or `max_age=0` to read the site now.

Methods: `search` (Python, JavaScript/TypeScript, PHP, Ruby, Java) · `Search` (Go) · `SearchAsync` (C#)

Parameters:

- `q` (string, optional): place name to resolve, e.g. a city or country. Example: `paris`.
- `types` (string, optional): optional comma list of kinds to search instead of geos (geo, accommodation, attraction, attraction_product, eatery, airline, ship, cruise_line); omit for cities, regions and countries.
- `limit` (integer, optional): Rows in one page, 1 to 200 (default 50).
- `offset` (integer, optional): Rows to skip before the page starts (default 0).
- `fields` (string, optional): Row fields to keep in a list answer, comma separated (at most 50). A dot reaches into an object, or into each object of an array (venue.city). A name no row has is a 400 that lists the fields a row has.
- `cursor` (string, optional): pagination.next_cursor of the previous page, sent with the same other params: the next page of the same stored copy of the list, so a walk never skips or repeats a row when the cache refreshes or the site reorders. A cursor for other params is 400 invalid_cursor; a copy that is gone is 410 cursor_expired (start again without cursor).
- `max_age` (integer, optional): Serve a stored answer only when it was read at most this many seconds ago (0 to 86400); older, the site is read again. Without it a stored answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is refresh=true. Any other value is 400 invalid_max_age.

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "query": "paris",
    "results": [
      {
        "geo_id": "187147",
        "name": "Paris",
        "type": "CITY",
        "parent": "Ile-de-France, France",
        "coordinates": {
          "latitude": 48.857037,
          "longitude": 2.349401
        },
        "url": "https://www.tripadvisor.com/Tourism-g187147-Paris_Ile_de_France-Vacations.html"
      }
    ],
    "pagination": {
      "count": 4,
      "has_more": false,
      "next_cursor": null
    },
    "fetched_at": "2026-11-27T17:55:11.533Z",
    "age": 0
  },
  "cached": null,
  "source": null,
  "pagination": {
    "total": null,
    "limit": null,
    "offset": null,
    "count": null,
    "has_more": null,
    "next_cursor": null
  },
  "fetched_at": "2026-11-25T09:30:00.000Z",
  "age": 0
}
```

</details>

### `GET /search-grouped`

Resolve a place or venue name to TripAdvisor locations, up to 20 best matches of each kind, grouped by kind.

Kinds come in this order: cities and regions, hotels, attractions, tours, restaurants, airlines, cruise ships, cruise lines. Results are deduplicated, can be ranked toward a lat/lng point and filtered by kind.

Each successful request uses 5 credits.

An answer is kept up to 6 hours and given again to the same request; `age` (or the `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or `max_age=0` to read the site now.

Methods: `search_grouped` (Python, Ruby) · `searchGrouped` (JavaScript/TypeScript, PHP, Java) · `SearchGrouped` (Go) · `SearchGroupedAsync` (C#)

Parameters:

- `q` (string, optional): place or venue name, e.g. a city, landmark or hotel. Example: `Istanbul`.
- `lat` (string, optional): optional latitude to rank results near (give together with lng).
- `lng` (string, optional): optional longitude to rank results near (give together with lat).
- `types` (string, optional): optional comma list of kinds to keep: geo, accommodation, attraction, attraction_product, eatery, airline, ship, cruise_line (e.g. geo for cities and countries only); the filter keeps the ranking of the unfiltered list.
- `max_age` (integer, optional): Serve a stored answer only when it was read at most this many seconds ago (0 to 86400); older, the site is read again. Without it a stored answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is refresh=true. Any other value is 400 invalid_max_age.

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "query": "Istanbul",
    "center": null,
    "results": [
      {
        "geo_id": "293974",
        "name": "Istanbul",
        "type": "CITY",
        "parent": "Türkiye, Europe",
        "coordinates": {
          "latitude": 41.00986,
          "longitude": 28.95707
        },
        "url": "https://www.tripadvisor.com/Tourism-g293974-Istanbul-Vacations.html",
        "thumbnail": {
          "url": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/1e/09/7b/8e/ortakoy-mosque.jpg?w=400&h=-1&s=1",
          "url_template": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/1e/09/7b/8e/ortakoy-mosque.jpg?w={width}&h={height}&s=1",
          "max_width": 2048,
          "max_height": 1299
        }
      }
    ],
    "pagination": {
      "count": 82,
      "has_more": false,
      "next_cursor": null
    },
    "fetched_at": "2026-11-27T17:55:12.413Z",
    "age": 0
  },
  "cached": null,
  "source": null,
  "fetched_at": "2026-11-25T09:30:00.000Z",
  "age": 0
}
```

</details>

### `GET /search-places`

Resolve a place or venue name to up to 10 TripAdvisor locations of any kind (cities, hotels, attractions, tours, restaurants), optionally ranked toward a lat/lng point.

Each successful request uses 5 credits.

An answer is kept up to 6 hours and given again to the same request; `age` (or the `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or `max_age=0` to read the site now.

Methods: `search_places` (Python, Ruby) · `searchPlaces` (JavaScript/TypeScript, PHP, Java) · `SearchPlaces` (Go) · `SearchPlacesAsync` (C#)

Parameters:

- `q` (string, optional): place or venue name, e.g. a city, landmark or hotel. Example: `Galata Tower`.
- `lat` (string, optional): optional latitude to rank results near (give together with lng).
- `lng` (string, optional): optional longitude to rank results near (give together with lat).
- `types` (string, optional): optional comma list of kinds to search (geo, accommodation, attraction, attraction_product, eatery, airline, ship, cruise_line); omit for every kind.
- `max_age` (integer, optional): Serve a stored answer only when it was read at most this many seconds ago (0 to 86400); older, the site is read again. Without it a stored answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is refresh=true. Any other value is 400 invalid_max_age.

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "query": "Galata Tower",
    "center": null,
    "results": [
      {
        "geo_id": "295194",
        "name": "Galata Tower",
        "type": "ATTRACTION",
        "parent": "Istanbul, Türkiye",
        "coordinates": {
          "latitude": 41.02558,
          "longitude": 28.97412
        },
        "url": "https://www.tripadvisor.com/Attraction_Review-g293974-d295194-Reviews-Galata_Tower-Istanbul.html",
        "thumbnail": {
          "url": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/1c/25/a7/16/galata-kulesi.jpg?w=400&h=-1&s=1",
          "url_template": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/1c/25/a7/16/galata-kulesi.jpg?w={width}&h={height}&s=1",
          "max_width": 782,
          "max_height": 1310
        }
      }
    ],
    "pagination": {
      "count": 10,
      "has_more": false,
      "next_cursor": null
    },
    "fetched_at": "2026-11-27T17:55:11.836Z",
    "age": 0
  },
  "cached": null,
  "source": null,
  "fetched_at": "2026-11-25T09:30:00.000Z",
  "age": 0
}
```

</details>

## More

- [Tripadvisor API page](https://maviapi.com/apis/tripadvisor?utm_source=github&utm_medium=readme&utm_campaign=sdk-tripadvisor): live examples and the changelog.
- [OpenAPI document](https://api.maviapi.com/v1/apis/tripadvisor/openapi.json) and [Postman collection](https://api.maviapi.com/v1/apis/tripadvisor/postman.json).
- [maviapi MCP server](https://maviapi.com/docs#mcp): the same API as tools for Claude, Cursor and other AI agents.
- [All maviapi APIs](https://maviapi.com/apis?utm_source=github&utm_medium=readme&utm_campaign=sdk-tripadvisor). Need a website that is not there? [Ask for it](https://maviapi.com/?utm_source=github&utm_medium=readme&utm_campaign=sdk-tripadvisor) and get an API for it.

Other unofficial SDKs: [Airbnb](https://github.com/maviapi-sdks/airbnb-unofficial-sdk) · [Booking.com](https://github.com/maviapi-sdks/booking-unofficial-sdk) · [Brave Search](https://github.com/maviapi-sdks/search-brave-unofficial-sdk) · [FlightList](https://github.com/maviapi-sdks/flightlist-unofficial-sdk) · [GetYourGuide](https://github.com/maviapi-sdks/getyourguide-unofficial-sdk) · [Google Search](https://github.com/maviapi-sdks/google-search-unofficial-sdk) · [Kiwi.com](https://github.com/maviapi-sdks/kiwi-unofficial-sdk) · [Madrid Cultural Agenda](https://github.com/maviapi-sdks/madrid-cultural-agenda-unofficial-sdk) · [MarineTraffic](https://github.com/maviapi-sdks/marinetraffic-unofficial-sdk) · [Speedtest](https://github.com/maviapi-sdks/speedtest-unofficial-sdk) · [Trainline](https://github.com/maviapi-sdks/trainline-unofficial-sdk) · [Trendyol](https://github.com/maviapi-sdks/trendyol-unofficial-sdk) · [Yemeksepeti](https://github.com/maviapi-sdks/yemeksepeti-unofficial-sdk) · [YouTube](https://github.com/maviapi-sdks/youtube-unofficial-sdk)

## License

MIT. See [LICENSE](LICENSE).
