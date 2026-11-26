## SafeZone

### Objectives

In this project, you will enhance the code quality and security of your e-commerce microservices project by setting up automated code quality checks using SonarQube. Additionally, you will integrate SonarQube with your GitHub repository to track code quality and ensure that bad practices are avoided.

### Instructions

#### 1. SonarQube Setup with Docker**

- Pull the SonarQube Docker image and run it on your local environment.
- **Hint**: You can use the official SonarQube Docker image available on Docker Hub.

#### 2. SonarQube Configuration**

- Access the SonarQube web interface running on your local environment.
- Configure SonarQube to work with your e-commerce microservices project's codebase.

#### 3. GitHub Integration**

- Integrate SonarQube with your GitHub repository.
- Configure webhooks or GitHub Actions to trigger code analysis on every push to the repository.

#### 4. Code Analysis**

- Automate code analysis using SonarQube during the CI/CD pipeline.
- Configure the pipeline to fail if code quality or security issues are detected by SonarQube.

#### 5. Continuous Monitoring**

- Ensure that SonarQube runs regularly to provide continuous monitoring of code quality and security.

#### 6. Review and Approval Process**

- Implement a code review and approval process to ensure that code quality improvements are reviewed and approved by team members.

#### Bonus

- Set up email or Slack notifications for code analysis results.
- Integrate SonarQube with IDEs (Integrated Development Environments) to provide developers with real-time code quality feedback during development.

### Testing

Your project will be assessed based on:

- Successful setup and configuration of SonarQube using Docker.
- Integration of SonarQube with the GitHub repository and CI/CD pipeline.
- Effective code analysis and detection of code quality and security issues.
- Implementation of code review and approval processes.

### Resources

- [SonarQube Official Documentation](https://docs.sonarqube.org/latest/)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)


---

## Reconstruction learning guide

> Editorial teaching supplement only; the exact original 01edu statement above and [canonical audit](./audit/README.md) are preserved and retain assessment authority.

### Prerequisites

A microservices codebase (the e-commerce project) and, ideally, [`mr-jenk`](../mr-jenk/README.md) for the CI pipeline. Basic Docker.

### Skills, Tech Stack & Concepts

**Static analysis and quality gates with SonarQube**: running SonarQube in Docker, analysing the project, integrating with GitHub (webhooks or Actions) to scan on push, failing CI on quality/security findings, and a review/approval process so issues are fixed before merge.

### Suggested implementation milestones

1. Run SonarQube via Docker and open its web UI.
2. Configure analysis for the microservices project.
3. Trigger analysis on every push via webhook or GitHub Actions.
4. Make the pipeline fail when the quality gate fails.
5. Document the review/approval process.

### Independent test matrix

- [ ] SonarQube runs in Docker and analyses the project.
- [ ] Analysis is triggered automatically on push.
- [ ] CI fails on quality/security issues.
- [ ] A review/approval step is in place.

### Source and dependency caveats

SonarQube versions and rule profiles change results; record the version and profile you used.

### Learning Resources

- [SonarQube documentation](https://docs.sonarsource.com/sonarqube-server/latest/)
- [GitHub Actions documentation](https://docs.github.com/en/actions)
- [SonarScanner](https://docs.sonarsource.com/sonarqube-server/latest/analyzing-source-code/scanners/sonarscanner/)
- [Original statement](./README.md) and [original audit](./audit/README.md)

---

**Navigation:** [↑ Java projects](../INDEX.md) · [Curriculum map](../../README.md)
