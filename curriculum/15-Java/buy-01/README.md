## Microservices with Angular

### Objectives

Develop an end-to-end e-commerce platform with Spring Boot microservices and Angular. The platform should support user registration (either as a client or seller), authentication, product CRUD functionality exclusively for sellers, and media management for product images.

### Instructions

#### 1. Microservices Setup

- Set up your microservice architecture. Consider Kafka for services communications.

#### 2. Enhanced Database Design

![DataBase Design](./Database-Design.png)

#### 3. API Development Enhancement

- **User Microservice**:
    - Users can register as clients or sellers, with sellers having the option to upload an avatar.
    - Authentication and profile management functions should be available.

- **Product Microservice**:
    - CRUD operations for products, with only authenticated sellers being able to create/update/delete their products.
    - Products should support an associated list of images.

- **Media Microservice**:
    - Handle media uploads with a size limit of 2MB.
    - Ensure only legitimate image files are uploaded.

#### 4. Front-end Development with Angular

- **Sign-In/Up Pages**: Implement authentication views. Sellers should have the option to upload/update their avatar.
- **Seller Product Management**: A dashboard where sellers can manage their products, including uploading images.
- **Product Listing**: A simple view to display all products without filtering or search capabilities.
- **Media Management**: A dedicated view for sellers to manage and upload media specifically for their products. Ensure appropriate file size and type validation.

#### 5. Authentication & Authorization

- Implement role-based authentication.
- Use **Spring Security** with **JWT** or **OAuth2** to distinguish between clients and sellers, ensuring only sellers can manage products and their associated media.

#### 6. Error Handling and Validation

- Provide feedback for incorrect file types or when exceeding the upload size limit.
- Handle cases like a client trying to add a product or a seller trying to modify another seller's product.
- Provide validation for all forms in the application.

#### 7. Security Measures

- **HTTPS Encryption**: Always use HTTPS to encrypt data in transit. Consider tools like **Let's Encrypt** for free SSL certificates.
- **Sensitive Information Protection**: Protect sensitive user information. Passwords and other details should never be exposed in API responses.
- **Password Security**: Use **Spring Security** to hash and salt passwords before saving them in the MongoDB database.
- **Access Control**: Ensure only the seller who created a product can modify or delete it and manage its media.

### Testing

Emphasize testing:
- Role-based functionalities.
- Media upload constraints.
- Authentication flows.
- Data integrity for product and media management by sellers.

### Resources
[Spring Boot Microservices Guide](https://spring.io/guides/tutorials/rest/)
[Spring Cloud Eureka Service Discovery Client Setup](https://www.baeldung.com/spring-cloud-netflix-eureka)  
[Let's Encrypt for ssl(HTTPS)](https://letsencrypt.org/getting-started/)

---

## Reconstruction learning guide

> Editorial teaching supplement only; the exact original 01edu statement above and [canonical audit](./audit/README.md) are preserved and retain assessment authority.

### Prerequisites

[`lets-play`](../lets-play/README.md) for Spring Boot + security, plus Angular basics. First part of the three-project e-commerce build; continued in [`buy-02`](../buy-02/README.md).

### Skills, Tech Stack & Concepts

A **microservice architecture** (User, Product, Media services, optionally Kafka for inter-service messaging), role-based auth (client vs seller) with **Spring Security + JWT/OAuth2**, file/media upload with size (2 MB) and MIME-type validation, and an Angular front end for sign-in/up, seller product management and listing. The database design is given in [`Database-Design.png`](./Database-Design.png).

### Suggested implementation milestones

1. Stand up the User, Product and Media services and a gateway/discovery mechanism.
2. Implement registration (client/seller), JWT/OAuth2 auth and profile management.
3. Product CRUD restricted to the owning seller; attach image lists.
4. Media service: enforce 2 MB limit and image-only validation.
5. Angular views for auth, seller dashboard and product listing.

### Independent test matrix

- [ ] Only authenticated sellers can create/update/delete their own products.
- [ ] Media uploads reject oversize and non-image files with clear feedback.
- [ ] Passwords hashed+salted; no sensitive data in responses; HTTPS in transit.
- [ ] A client cannot add products; a seller cannot modify another seller's product.

### Source and dependency caveats

The statement suggests Kafka and Eureka; justify the stack you actually used. Use self-signed/Let's-Encrypt certs only in your own environment and keep secrets out of the repo.

### Learning Resources

- [Spring Boot microservices guide](https://spring.io/guides/tutorials/rest/)
- [Spring Cloud Netflix Eureka (Baeldung)](https://www.baeldung.com/spring-cloud-netflix-eureka)
- [Angular documentation](https://angular.dev/)
- [Original statement](./README.md) and [original audit](./audit/README.md)

---

**Navigation:** [↑ Java projects](../INDEX.md) · [Curriculum map](../../README.md)
