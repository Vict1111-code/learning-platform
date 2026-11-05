## ascii-art-web-dockerize

### Objectives

You must follow the same [principles](../README.md) as the first subject.

- For this project you must create at least :

  - one Dockerfile
  - one image
  - one container

- You must apply [metadata](https://docs.docker.com/config/labels-custom-metadata/) to Docker objects.

- You have to take caution of unused object (often referred to as "garbage collection").

### Instructions

- The web server must be created in **Go**.
- The code must respect the [good practices](../../good-practices/README.md).
- You must use Docker.
- The project must have a **Dockerfile**.
- Your Dockerfile must respect the [Dockerfile good practices](https://docs.docker.com/develop/develop-images/dockerfile_best-practices/).

### Allowed packages

- Only the [standard go](https://golang.org/pkg/) packages are allowed.

### Usage

- You can see all about Docker on [docker docs](https://docs.docker.com/).

This project will help you learn about :

- Client utilities.
- The basics of web :
  - Server
  - HTML
  - HTTP
- Ways to receive data.
- Ways to output data.
- Learning what is [docker](https://docs.docker.com).
- Using and [setting up Docker](https://docs.docker.com/get-started/) :
  - Services and dependencies.
  - Containerizing an application.
  - Compatibility/Dependency.
  - Creating images.

---

## Reconstruction learning guide

> **Editorial supplement:** the original 01edu statement above and [original peer audit](./audit/README.md) remain intact. This section is not an implementation solution or a replacement for original evaluation criteria.

### Skills, Tech Stack & Concepts

- **Estimated level:** Intermediate deployment extension (editorial).
- **Tech stack:** Go, only source-permitted Go packages, HTML and CSS where applicable, shell and Docker when explicitly required.
- **Prerequisites:** Complete a working `ascii-art-web`; understand HTTP ports, processes, images, containers and file-based template/banner dependencies.
- **Core engineering concepts:** Dockerfile authoring, build context, image and container lifecycle, publishing ports, metadata labels, resource cleanup and reproducible startup.

### Implementation milestones

Identify runtime templates, CSS and banner assets; build an image from a Dockerfile; start a container exposing the HTTP service; inspect its filesystem and labels; verify the service from outside the container.

### Independent validation and edge cases

`docker image build` succeeds; `docker container run` serves the app; required template and banner assets exist in the container; correct host/container port mapping, labels, and container cleanup; original permitted Go packages respected.

Use the original audit for the final acceptance checklist. Validate all existing behavior after adding optional extensions; do not assume a bonus feature changes the base project's required HTTP contract.

### Learning Resources

- [Dockerfile reference](https://docs.docker.com/reference/dockerfile/)
- [Docker Dockerfile best practices](https://docs.docker.com/build/building/best-practices/)
- [Docker labels](https://docs.docker.com/engine/manage-resources/labels/)
- [Go HTTP server](https://pkg.go.dev/net/http)
- [Official 01edu good practices](../../good-practices/README.md)
