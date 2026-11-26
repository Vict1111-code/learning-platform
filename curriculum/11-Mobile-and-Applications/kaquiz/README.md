## kaquiz

### Instructions

The mobile app you will need to develop is designed to allow users to connect with their friends and track their last known location. Upon logging into the app via email, users need to be able to search for their friends by email and send friend requests. Once two users have become friends within the app, they will be able to see each other's last known location when the app is turned on.

The app needs to use location tracking technology to determine the last known location of each user. This technology will be able to determine the users location within a certain degree of accuracy, depending on the capabilities of the device being used.

Overall, the app is designed to be a fun and interactive way for users to stay connected with their friends and see where they've been. Whether you're meeting up for a night out on the town or just keeping tabs on your friends whereabouts, this app is sure to be a hit with anyone who loves mobile technology.

This app is fullstack, therefore you will have to implement both backend and frontend for the project. For the frontend part, make sure to add following functionality:

- Authentication via email:

  - Implement a secure and user-friendly email authentication mechanism.

- Ability to search for friends via email:

  - Design a search feature that enables users to find their friends efficiently.

- Sending friends request:

  - Create a user-friendly interface to send friend requests and implement the appropriate validation to avoid duplicate requests or invalid email addresses.

- Denying/Accepting friend requests:

  - Provide clear and intuitive options for users to accept or decline incoming friend requests.

- Deleting friends from the list:

  - Design a straightforward process for users to remove friends from their friend list.

- Viewing friends last known location on the map:

  - Develop a visually appealing and informative display to show your friends locations incorporating `maps` or `geolocation` services to provide accurate location data.

To keep users location up to date, each time the app is open, current location must be sent to the server every 5 seconds.

Backend implementation and Swagger details:

- Refer to the provided [swagger.yml](swagger.yml) file for backend implementation details.
- Ensure the backend functionality aligns with the frontend requirements.

#### Hints

To ensure accurate location tracking and smooth backend integration, keep the following points in mind:

- Location tracking technology:

  - Utilize appropriate location tracking technologies compatible with various devices.
  - Account for different levels of accuracy based on the capabilities of the user's device.

- Sending location updates to the server:

  - Implement a mechanism that sends the user's current location to the server.
  - Set the interval to every 5 seconds when the app is open to maintain up-to-date location data.

---

## Reconstruction learning guide

> Editorial teaching supplement only; the exact original 01edu statement above and [canonical audit](./audit/README.md) are preserved and retain assessment authority.

### Prerequisites

The Flutter Piscine plus a backend you implement. **Fullstack**: the backend contract is the bundled [`swagger.yml`](./swagger.yml).

### Skills, Tech Stack & Concepts

A **fullstack friend-location app**: email auth, searching users by email, friend requests (send/accept/deny/delete), and showing friends' last known location on a **map**, with the client pushing its location every 5 seconds. You implement both the API (to the Swagger spec) and the Flutter client.

### Suggested implementation milestones

1. Read `swagger.yml` and implement the backend endpoints it defines.
2. Build email authentication on both tiers.
3. Implement user search and the friend-request lifecycle.
4. Add location capture and push the current location every 5 seconds while open.
5. Render friends' last known locations on a map.

### Independent test matrix

- [ ] Backend matches the Swagger contract.
- [ ] Duplicate/invalid friend requests are rejected.
- [ ] Location updates are sent every 5 seconds while the app is open.
- [ ] Friends' last known locations display on the map.

### Source and dependency caveats

**Naming discrepancy (original left unchanged):** the folder/title is `kaquiz`, but the statement describes a friend-location tracker, not a quiz app — build what the statement and `swagger.yml` specify. Location tracking is sensitive: request permission explicitly, disclose it, and keep test data to your own accounts.

### Learning Resources

- [OpenAPI/Swagger specification](https://swagger.io/specification/)
- [google_maps_flutter package](https://pub.dev/packages/google_maps_flutter)
- [geolocator package](https://pub.dev/packages/geolocator)
- [Original statement](./README.md) and [original audit](./audit/README.md)

---

**Navigation:** [↑ Mobile and Applications projects](../INDEX.md) · [Curriculum map](../../README.md)
