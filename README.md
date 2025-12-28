# lab-fastapi-uv-crud
**Project:** Team Task & Time Tracking System

---

## 1. Purpose

The system shall manage teams, projects, tasks, and time tracking for users working collaboratively.  
The backend must enforce business rules related to team membership, task lifecycle, and time logging.

---

## 2. Actors

- **User**: A person who belongs to one or more teams and logs time on tasks.
- **Team Administrator**: A user with elevated permissions inside a team.

---

## 3. Domain Concepts

The system shall manage the following concepts:
- Users
- Teams
- Team memberships with roles
- Projects
- Tasks
- Time entries

---

## 4. Functional Requirements

### 4.1 User Management
- The system shall support multiple users.
- A user may belong to zero or more teams.
- A user’s identity is assumed to be known for each request.

---

### 4.2 Team Management
- The system shall allow creating teams.
- Each team shall have a name and creation date.
- When a team is created, the creator shall automatically become a member with administrator role.
- A team shall have one or more members.
- Team membership shall include a role indicating permissions.

---

### 4.3 Team Membership Rules
- A user may belong to multiple teams.
- Each team member shall have exactly one role.
- Only administrators shall be allowed to create projects within a team.

---

### 4.4 Project Management
- A project shall belong to exactly one team.
- A team may have multiple projects.
- Projects shall have a status indicating whether they are active or archived.
- Projects shall be created only if the team is active.
- Projects shall not be permanently deleted.
- Projects may be archived, making them read-only.

---

### 4.5 Task Management
- A task shall belong to exactly one project.
- A project may have multiple tasks.
- Tasks shall have a status representing their progress.
- Tasks may only be created within active projects.
- Tasks in archived projects shall be immutable.
- When all tasks in a project are completed, the project shall automatically be archived.

---

### 4.6 Time Tracking
- Users shall be able to log time entries on tasks.
- Each time entry shall record:
  - The user
  - The task
  - The amount of time spent
  - The date of work
- A user may only log time on tasks belonging to teams of which they are a member.
- Time entries shall not be allowed on completed tasks.
- A user shall not be allowed to log more than 8 hours of time per day across all tasks.
- Time entries shall be immutable once created.

---

### 4.7 Reporting
- The system shall provide a summary of time spent by a user for a given day.
- The system shall provide a summary of time spent per task.
- The system shall provide a summary of time spent per project.

---

## 5. Data Consistency Rules

- All operations that modify multiple related records shall be atomic.
- Partial updates shall not leave the system in an inconsistent state.
- Derived values (such as total time spent) shall always reflect persisted data.

---

## 6. Data Transfer Requirements

- External representations of data shall not expose internal identifiers.
- Input data shall be validated before processing.
- Output data shall reflect the current persisted state of the system.

---

## 7. Non-Functional Requirements

- The system shall be implemented as a backend-only application.
- The system shall persist data in a relational database.
- The system shall support concurrent users.
- The system shall provide meaningful error messages for invalid operations.
- The system shall be suitable to be completed by a mid-level developer within approximately three days.
