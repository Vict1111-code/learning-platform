## Angul-It

### Objectives

Develop a multiple-stage captcha web application using the latest version of Angular.

### Instructions

#### 1. Environment Setup

- Set up a new Angular application using the Angular CLI.
- Familiarize yourself with the generated project structure.
- Install any necessary dependencies to facilitate your development.

#### 2. Component Creation

- Establish vital components for the application, including but not limited to: `HomeComponent`, `CaptchaComponent`, and `ResultComponent`.

#### 3. Captcha Challenges

- Design the `CaptchaComponent` to challenge the user by identifying specific images from a grid.
- Empower users with the ability to revisit previous stages.

#### 4. Form Validation

- Implement robust form validation for every challenge. Ensure that users cannot transition to subsequent challenges without adequately completing the present one.

#### 5. State Management

- Harness Angular's state management to meticulously record user progression across challenges. Should the user opt to refresh the page, their progress must remain intact.

#### 6. Results Page

- Following the completion of all challenges, seamlessly redirect users to a results page. This page should present the challenge results and offer an option to embark on a new challenge.
- To maintain the challenge's integrity, prevent direct access to the results page without challenge completion. If a user attempts this, revert them to the challenge page.

### Bonus:

1. Diversify the challenge types and randomly allocate a unique set for each user session (e.g., image selection, math problem-solving, text input).
2. Incorporate animations to ensure fluid transitions between challenges.
3. Optimize the application for responsiveness, ensuring a seamless experience on both desktop and mobile platforms.
4. Construct comprehensive unit tests for your components.

### Testing

Your project will be extensively tested for the following aspects:

- Correctness of  components (`HomeComponent`, `CaptchaComponent`, and `ResultComponent`) implementation 
  
- form validation and captcha result.
  
- correctness of state management implementation and data saving in the browser.



---

## Reconstruction learning guide

> Editorial teaching supplement only; the exact original 01edu statement above and [canonical audit](./audit/README.md) are preserved and retain assessment authority.

### Prerequisites

The [Java Piscine](../../00-Piscines/piscine-java/QUESTS.md) and basic web front-end work (HTML/CSS/TypeScript). This is an **Angular** project, so install Node.js and the Angular CLI.

### Skills, Tech Stack & Concepts

Angular application structure (components, routing, services), reactive/template-driven **form validation**, client-side **state management** that survives a page refresh (persisted to `localStorage`/`sessionStorage`), route guards to stop direct navigation to the results page, and a multi-stage wizard flow. A CAPTCHA here is a UI/logic exercise, not a security control.

### Suggested implementation milestones

1. Scaffold the app with the Angular CLI and create `HomeComponent`, `CaptchaComponent`, `ResultComponent`.
2. Build one image-grid challenge with validation that blocks advancing until it is solved.
3. Chain stages with the ability to revisit a previous stage.
4. Persist progress so a refresh keeps the user's place.
5. Add a route guard so `/result` is only reachable after completing all stages.

### Independent test matrix

- [ ] The three components exist and behave as specified.
- [ ] Form validation prevents skipping an unsolved challenge.
- [ ] State survives a page refresh.
- [ ] Direct access to the results page redirects back to the challenge.

### Source and dependency caveats

The statement says 'latest version of Angular'; pin the exact version you used in your README so auditors can reproduce. CAPTCHA logic here is for learning flow control, not bot resistance.

### Learning Resources

- [Angular documentation](https://angular.dev/)
- [Angular forms & validation](https://angular.dev/guide/forms)
- [Angular router & route guards](https://angular.dev/guide/routing)
- [Original statement](./README.md) and [original audit](./audit/README.md)

---

**Navigation:** [↑ Java projects](../INDEX.md) · [Curriculum map](../../README.md)
