# Design Team Reference — Caring For Life VMS

**Compiled:** Apr 30, 2026  
**Purpose:** Reference document for the design team to use when refining screens for the Caring For Life Volunteer Management System (VMS).

---

## 1. Project Context

NUS Developer Group (DG) is building a **web-based Volunteer Management System (VMS)** for Caring For Life (CFL), a non-profit that trains and mobilises community volunteers. The system replaces manual workflows (email blasts, Eventbrite, Excel tracking) with an integrated portal.

**Delivery Date:** 17 May 2026  
**Frontend Stack:** React + TailwindCSS + ShadCN UI components  
**Reference site for branding:** [https://caringforlifesg.org](https://caringforlifesg.org)

---

## 2. Design Team Responsibilities (by iteration)

### Iteration 1 — Sept–Oct 2025 *(already underway/completed)*

- Complete mock-ups for the **Minimum Viable Product (MVP)** with reference to the CFL website for colours and wording.
- Share wireframe designs for: Landing page, Login page, Home page, Training Session Booking, Database Management page.
- Gain approval from CFL on wireframe designs and iterate on feedback.

### Iteration 2 — Dec 2025 *(in progress)*

- Share wireframe for **Analytics and Reporting** page.
- UAT testing for Milestone 1 — check alignment with approved designs.
- Share wireframe for next feature after Milestone 1.

### Iteration 3 — Jan–Mar 2026 *(current / upcoming)*

- **Complete finalised frontend designs** for all screens.
- Assist and provide UX input alongside the Product team.
- Clarify design and user flow for the tech team throughout.
- Share wireframes for remaining features as they are built.
- UAT testing for Milestone 2 and Milestone 3 — verify alignment with implemented designs.

---

## 3. Branding & Visual Design Requirements

### 3.1 Colours

- **Must match CFL's existing website colour palette** — the current website (caringforlifesg.org) is the primary brand guide.
- **Specific feedback from CFL (Milestone 1 review):**
  - Login page: the **light green side panel must match the green in the CFL logo** exactly — not a different shade.
  - **Pages must be more vibrant** — avoid designs that look black-and-white or overly minimal.

### 3.2 Typography

- Fonts must follow the CFL website's typography standards.
- The current CFL website serves as a reference for fonts, positioning, and overall tone.

### 3.3 Logo & Identity

- The CFL logo must appear in all relevant headers / branded surfaces.
- Maintain CFL's existing look and feel — do **not** invent a new brand identity.

### 3.4 Overall Tone

- The system must **preserve Caring For Life's identity** — professional, accessible, community-oriented.
- Avoid a corporate "cold" look; the organisation deals with vulnerable communities.

---

## 4. Screens to Design / Refine

The following screens have been identified across all documents as required. Many have been started; the design team must ensure final polished versions are ready.

### 4.1 Authentication Flow


| Screen                       | Notes                                                                                                                                                                               |
| ---------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Start / Landing Page**     | Public-facing entry point. Should reflect CFL branding. Clarify CTA for different user types.                                                                                       |
| **Login Page**               | Fix: light green side accent must match the CFL logo green. Make more vibrant.                                                                                                      |
| **Sign Up Page**             | For new external volunteers. Collects: First Name, Last Name, last 4 of NRIC (PDPA-aligned), contact details. Note: sign-up creates an external/uncertified volunteer account only. |
| **Sign Up Success**          | Confirmation screen after successful registration.                                                                                                                                  |
| **Reset Password — Start**   | Initiate password reset flow.                                                                                                                                                       |
| **Reset Password — Ongoing** | Show "email sent" / in-progress state.                                                                                                                                              |
| **Reset Password — Alert**   | Error or warning state (e.g. invalid email).                                                                                                                                        |
| **Reset Password — Success** | Confirmation of successful password reset.                                                                                                                                          |


### 4.2 Home / Landing (Post-Login)


| Screen                                         | Notes                                                                                |
| ---------------------------------------------- | ------------------------------------------------------------------------------------ |
| **Volunteer Landing Page**                     | Personalised view for logged-in volunteers. Show upcoming sessions, profile summary. |
| **Volunteer Landing Page — Sidebar Collapsed** | Compact layout for smaller screens / collapsed nav.                                  |
| **Volunteer Landing Page — Sidebar Expanded**  | Full sidebar navigation visible.                                                     |


### 4.3 Event / Training Session Management


| Screen                      | Notes                                                                                                                  |
| --------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| **Event Management System** | Admin view of all events and training sessions.                                                                        |
| **Event Details**           | Detailed view of a single event. Include: date, venue (online/onsite), trainer slots, registered participants, status. |
| **Create New Event**        | Admin form to create a training session. Fields: date, time, venue type, capacity, trainer slots.                      |
| **Edit Event**              | Edit mode for an existing event.                                                                                       |
| **Edit Event — Success**    | Confirmation state after saving edits.                                                                                 |
| **Event Created**           | Confirmation state after a new event is created.                                                                       |
| **Warning — Edit**          | Warning modal/dialog when editing an event that has existing sign-ups.                                                 |
| **Calendar — Month View**   | Calendar showing all events in a monthly grid. Filter: events, trainings.                                              |
| **Calendar — Week View**    | Weekly calendar view.                                                                                                  |
| **Calendar — Day View**     | Daily calendar view.                                                                                                   |


### 4.4 Volunteer Management (Database Module)


| Screen                                      | Notes                                                                                                      |
| ------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| **Volunteer Management System — List View** | Table of all volunteers. Columns: Name, Certification Status, Activities, Training Sessions attended, etc. |
| **Volunteer Management System — Selected**  | State when one or more volunteers are selected (bulk actions available).                                   |
| **Volunteer Management System — Delete**    | Triggered when an admin selects volunteers for deletion.                                                   |
| **Delete Warning (Volunteer Management)**   | Confirmation/warning dialog before deleting volunteer records.                                             |
| **List**                                    | General list view (may be part of the VMS module or a reusable component).                                 |


### 4.5 Email Module


| Screen                        | Notes                                                                                             |
| ----------------------------- | ------------------------------------------------------------------------------------------------- |
| **Email / Compose**           | Main email composition screen. Admin composes message.                                            |
| **Email — Template Dropdown** | Dropdown to select a pre-set email template (booking confirmation, reminders, certificate, etc.). |
| **Email — BCC**               | BCC field added to the compose view.                                                              |
| **Email — BCC + CC**          | Both BCC and CC fields visible.                                                                   |
| **Email — Attachments**       | Attachment upload area in the compose view.                                                       |
| **Send Email**                | Confirmation/preview screen before sending. Includes recipient count and filter criteria used.    |


### 4.6 Analytics & Reporting


| Screen                  | Notes                                                                                                                          |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| **Analytics Dashboard** | Admin dashboard showing: KPI summary cards, trends graph (6/12 months), certification status pie chart, custom report builder. |


---

## 5. User Roles & Access — Design Implications

The system has **three access tiers**, and the design must reflect this through navigation, available features, and visual indicators.


| Role                              | Description                                                       | Screens Accessible                                             |
| --------------------------------- | ----------------------------------------------------------------- | -------------------------------------------------------------- |
| **External / General Public**     | Newly signed up, not yet trained.                                 | Landing page, Calendar (view only), Events (view/sign up)      |
| **Certified Volunteer (Trainer)** | Has completed CFL's 2×4-hour trainee programme and been approved. | All volunteer screens + trainer availability form              |
| **Admin (CFL Staff)**             | Full access.                                                      | Everything: VMS, Analytics, Email, Event management, Approvals |


**Design note:** Role-based navigation should be clearly differentiated. Volunteers should not see admin-only features. Consider a clean sidebar that adapts to role.

---

## 6. UX & Accessibility Requirements

### 6.1 Mobile-Friendliness

- **Mobile-friendly is a firm requirement.** Most volunteers access information via phone.
- All screens must be **responsive** — design for both mobile and desktop breakpoints.
- A responsive web interface is preferred over a separate mobile app (for now).

### 6.2 Usability

- Staff and volunteers must be able to **easily navigate** for common tasks: booking sessions, logging in, accessing the volunteer database.
- Admin access to the volunteer database should feel **intuitive with minimal friction**.
- Ensure **good readability** — font sizes, contrast ratios, spacing.

### 6.3 Multi-language (KIV — Keep In View)

- Multi-language support (Mandarin, Malay, Tamil) is desirable but not a firm requirement for this AY.
- Design screens in a way that can accommodate translations in the future (avoid text-heavy fixed-width layouts).

---

## 7. Key Feature Flows to Validate in Designs

### 7.1 Training Session Booking (Volunteer-facing)

1. Volunteer views available training slots in calendar.
2. Volunteer selects a slot → confirmation email sent with venue details and QR code.
3. Slot is marked unavailable once booked.
4. Waiting list: if slot fills up, volunteer is wait-listed → promoted automatically if a slot opens.

### 7.2 Trainer Availability Selection (Admin-facing)

1. Admin creates a training session.
2. Trainers receive a Google Form (or in-system form) for availability two months in advance.
3. System auto-selects trainers based on priority matrix:
  - Uncertified trainers close to certification.
  - Certified trainers with lowest usage.
  - Remaining certified trainers.
4. Admin can manually override trainer assignment.
5. CFL approves — automated confirmation email sent to assigned trainers.

### 7.3 Email Automation Flows (visible in email module designs)

Automated emails must be clearly represented in the email template screens:

- Booking confirmation
- Pre-course training form (sent on registration)
- Reminders: 2 weeks, 1 week, 5 days, 1 day before event
- Post-training evaluation form (sent 2 months after training)
- Certificate (auto-generated, name + date, sent after CFL approval)
- Refresher course invites

### 7.4 Volunteer Management Filtering

Admin must be able to filter the volunteer list by:

- Certification status: Certified / Pending CFL Approval / Uncertified
- Activity type: Presenter, Role Play, Booth Manning, Speaker
- Volunteer type: Volunteer, Trainer, Speaker
- Number of training sessions attended
- Email opt-in/opt-out status

### 7.5 Analytics Dashboard

Dashboard must visually display:

- Total training sessions (current month)
- Total people trained (current month)
- Total newly certified volunteers (current month)
- Cumulative certified volunteers total
- Average attendance per session
- Trends graph over 6 or 12 months (bar/line chart)
- Certification status breakdown (pie chart: Certified vs. Completed Training Uncertified)

---

## 8. Outstanding Design Feedback from CFL (Milestone 1 Review)

These are **action items raised directly by CFL** that must be addressed:

1. **Login page — green accent colour:** Change the light green side panel to match the exact green in the CFL logo.
2. **Vibrance:** All pages need to be more colourful and vibrant. The current black-and-white aesthetic is not aligned with CFL's brand.
3. **Calendar — filtering:** Consider whether volunteers can filter events by type (trainings vs. events). Optionally preview only the next 3 months. Consider private event visibility controls.
4. **Volunteer profiles — personalisation:** Explore adding profile pictures, highest qualification, language spoken to volunteer profile pages.
5. **Role-based access differentiation:** The calendar and events view for uncertified (3rd party) users should only show Home, Calendar, and Events. Richer features become available once certified.

---

## 9. Screens Currently in `/screens` Folder

The following screens exist and serve as the current baseline for refinement:

**Auth:** `start_page`, `login_page`, `sign_up_page`, `sign_up_success`, `reset_password_start`, `reset_password_ongoing`, `reset_password_alert`, `reset_password_success` (each with `-1` mobile variant)

**Volunteer Portal:** `volunteer_landing_page`, `volunteer_landing_page (templated) (side bar collapsed)`, `volunteer_landing_page (templated) (side bar expanded)`

**Event & Calendar:** `event_management_system`, `event_details`, `create_new_event`, `edit_event`, `edit_event_success`, `event_created`, `warning_edit`, `calendar_day`, `calendar_week`, `calendar_month`

**Volunteer Management:** `volunteer_management_system`, `selected_volunteer_management_system`, `delete_volunteer_management_system`, `delete_warning_volunteer_management_system`, `list`

**Email:** `email`, `email_template_dropdown`, `email_bcc`, `email_bcc_cc`, `email_attachments`, `send_email`

**Analytics:** `analytics`

---

## 10. Summary Checklist for Design Team

- Fix login page green accent to match CFL logo colour exactly
- Increase vibrancy/colour across all screens — remove overly minimal/B&W look
- Ensure all screens use CFL brand colours and fonts (reference caringforlifesg.org)
- Confirm role-differentiated navigation is reflected in home/landing screens
- Verify all 3 calendar views (day/week/month) are functional and polished
- Ensure email module covers all automation templates (booking, reminders, certificates, etc.)
- Analytics dashboard shows all required KPIs and charts clearly
- All screens have responsive/mobile variants or are built responsively
- Profile picture / personalisation on volunteer profile page (CFL feedback item)
- Run UAT checks against final implemented screens at each milestone