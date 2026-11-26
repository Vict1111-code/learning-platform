## MR-Jenk

### Objectives

Within this module, you will set up a Continuous Integration (CI) and Continuous Deployment (CD) pipeline using Jenkins. This pipeline will automatically build, test, and deploy your e-commerce microservices project.

### Instructions

#### 1. Setting Up Jenkins

- Download, install, and configure Jenkins.
  - **Hint**: Use Jenkins official documentation or Docker to set up Jenkins.
- Set up build agents if necessary.

#### 2. Create a CI/CD Pipeline for Your E-commerce Platform

- Create a Jenkins Job that fetches the source code from your Git repository (e.g., GitHub).
- Set up build triggers to initiate a build whenever there's a new commit.
  
#### 3. Automated Testing

- Integrate automated tests within your pipeline.
  - **Hint**: Use JUnit for backend testing and Jasmine/Karma for Angular frontend testing.
- Ensure that the pipeline fails when a test fails.

#### 4. Deployment

- Automatically deploy your application to a server or platform of your choice after successful builds. Consider platforms like AWS, Heroku, or a local server.
- Implement a rollback strategy in case a deployment fails.

#### 5. Notifications

- Set up email or Slack notifications to inform team members of build status, whether it's a success or a failure.

### Bonus

- **Parameterized Builds**: Allow certain parameters to be customizable for each build run. For example, choose different deployment environments.
- **Distributed Builds**: Use multiple build agents to carry out builds in parallel or to build for different platforms or environments.

### Testing

Your CI/CD setup will be assessed on:

- Successful and automated fetching of the latest code changes.
- Effective implementation of automated tests and correct response to their outcomes.
- Proper deployment strategies, ensuring new versions are smoothly transitioned into live environments.
- The immediacy and accuracy of build and deployment notifications.
- (Bonus) The correct and innovative use of parameterized and distributed builds.

### Resources
[Jenkins Official Documentation](https://www.jenkins.io/doc/)
[JUnit Documentation](https://junit.org/junit5/docs/current/user-guide/)
[Jasmine/Karma Testing for Angular](https://angular.io/guide/testing)


---

## Reconstruction learning guide

> Editorial teaching supplement only; the exact original 01edu statement above and [canonical audit](./audit/README.md) are preserved and retain assessment authority.

### Prerequisites

A working e-commerce project to deploy (the buy-01/buy-02 line). Basic Docker and Git.

### Skills, Tech Stack & Concepts

**CI/CD with Jenkins**: pipelines (declarative `Jenkinsfile`), SCM polling/webhook build triggers, automated backend (JUnit) and Angular (Jasmine/Karma) tests that fail the build on failure, automated deployment with a **rollback** strategy, and build-status notifications (email/Slack). Bonus: parameterised and distributed builds.

### Suggested implementation milestones

1. Install Jenkins (Docker is simplest) and add agents if needed.
2. Create a pipeline that fetches the repo and builds on each new commit.
3. Run JUnit and Jasmine/Karma tests; fail the pipeline when any test fails.
4. Deploy on success to a target you control, with a rollback path.
5. Send build-status notifications.

### Independent test matrix

- [ ] A new commit triggers an automated build.
- [ ] A failing test fails the pipeline.
- [ ] Deployment works and can roll back.
- [ ] Notifications report success/failure.

### Source and dependency caveats

Keep deployment targets and credentials to environments you own; store secrets in Jenkins credentials, never in the repo. 'Platform of your choice' — document what you used.

### Learning Resources

- [Jenkins documentation](https://www.jenkins.io/doc/)
- [JUnit 5 user guide](https://junit.org/junit5/docs/current/user-guide/)
- [Angular testing guide](https://angular.dev/guide/testing)
- [Original statement](./README.md) and [original audit](./audit/README.md)

---

**Navigation:** [↑ Java projects](../INDEX.md) · [Curriculum map](../../README.md)
