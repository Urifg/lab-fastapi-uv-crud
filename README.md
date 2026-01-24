# lab-fastapi-uv-crud
**Project:** Team management

---

## 1. Purpose

The system shall manage teams for users working collaboratively.  
The backend must enforce business rules related to team membership.

---

## 2. Actors

- **User**: A person who belongs to one or more teams and logs time on tasks.
- **Admin**: A user with elevated permissions inside a team.

---

## 3. Domain Concepts

The system shall manage the following concepts:
- Users
- Teams
- Team memberships with roles

---

## 4. Functional Requirements

### 4.1 User Management
- [x] The system shall support multiple users.

- [x] A user may belong to zero or more teams.

- [x] A user’s identity is assumed to be known for each request.

---

### 4.2 Team Management
- The system shall allow creating teams to admins.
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

## 5. Data Consistency Rules

- All operations that modify multiple related records shall be atomic.
- Partial updates shall not leave the system in an inconsistent state.

---

## 6. Data Transfer Requirements

- Input data shall be validated before processing.
- Output data shall reflect the current persisted state of the system.

---

## 7. Non-Functional Requirements

- The system shall be implemented as a backend-only application.
- The system shall persist data in a relational database.
- The system shall support concurrent users.
- The system shall provide meaningful error messages for invalid operations.
- The system shall be suitable to be completed by a mid-level developer within approximately three days.
