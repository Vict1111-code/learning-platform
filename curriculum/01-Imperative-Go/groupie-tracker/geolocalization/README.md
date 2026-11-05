## groupie-tracker-geolocalization

### Objectives

You must follow the same [principles](../README.md) as the first subject.

- Groupie Tracker Geolocalization consists on mapping the different concerts locations of a certain artist/band given by the Client.

- You must use a process of converting addresses (ex: Germany Mainz) into geographic coordinates (ex: 49,59380 8,15052) which you must use to place markers for the concerts locations of a certain artist/band on a map.

- You are free to use the [Map API](https://rapidapi.com/blog/top-map-apis/) you found more appropriate.

### Instructions

- The backend must be written in **Go**
- You must handle website errors
- The code must respect the [good practices](../../good-practices/README.md)
- It is recommended to have **test files** for [unit testing](https://go.dev/doc/tutorial/add-a-test).

### Allowed packages

- Only the [standard Go](https://golang.org/pkg/) packages are allowed

### Usage

- Here is a simple [example](https://www.google.com/maps/place/Henderson+Island/@-24.3990887,-128.3627872,13.5z/data=!4m5!3m4!1s0x9e43f2cfaa5822c5:0x58ba891a3ed4565f!8m2!3d-24.3743846!4d-128.3270931) of the process of giving an address and returning a marker to the location.

This project will help you learn about :

- Manipulation and storage of data
- HTML
- Manipulation of Maps API
- Geolocation, geocoding, etc
- [Event](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Building_blocks/Events) creation and display
- JSON files and format

---

## Reconstruction learning guide

> Editorial supplement: the original 01edu task above and its [peer audit](./audit/README.md) remain unchanged. This guide does not replace the official specification or assume a working external API.

### Skills, Tech Stack & Concepts

- **Estimated difficulty:** Intermediate–Advanced integration (editorial).
- **Tech stack:** Go, source-permitted Go libraries, HTML/CSS and browser facilities as required; optional third-party map/geocoding service only where the original subject allows it.
- **Prerequisites:** Base Groupie Tracker concert locations, string normalization, geographic coordinates and client/server calls.
- **Core concepts:** Geocoding historic concert addresses, coordinate validation, map markers, repeated places, attribution/usage constraints and failure handling.

### Implementation milestones

Extract unique concert location strings from the source relation data; geocode reliably using a permitted service; cache successful results and show a fallback if mapping is unavailable.

### Independent tests and audit considerations

Use the original audit's Queen/ACDC/Imagine Dragons location expectations when data is available; verify coordinates, duplicate locations, geocoding failure and map legend/markers. Compare the original `audit/README.md` requirements without copying its example output as a hard-coded answer.

**Geocoding clarification:** The browser Geolocation API returns the device's location; it does not convert concert place names into latitude/longitude. Forward geocoding requires a geocoding provider such as Nominatim. The public OSMF Nominatim instance has a strict usage policy (maximum one request per second, identification, attribution and suitable caching); do not treat it as an unrestricted batch-geocoding service.

### Learning Resources

- [Nominatim Search API — forward geocoding](https://nominatim.org/release-docs/latest/api/Search/)
- [OpenStreetMap Nominatim policy](https://operations.osmfoundation.org/policies/nominatim/)
- [Go net/http](https://pkg.go.dev/net/http)
- [Original 01edu good practices](../../good-practices/README.md)
