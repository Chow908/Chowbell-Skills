# Leadership and Admin: business card

For: Owner or executive. Plain words, no setup detail. Each problem links to its technical card for the engineer, and back.

Goal of the department: Decide with good information.

[Technical side for Leadership and Admin](../technical/leadership.md) | [Matrix](../matrix.md) | [SOP template](../sop-templates/leadership.md) | [Router](../SKILL.md)

## SOP we ask for

Give us the SOP for how the office is run: how the inbox is triaged, what the weekly brief must contain, calendar and travel rules, spending authority, and what is confidential.

- **Inbox tags and response times** — How messages are labelled, what is urgent, and target response times.
- **Weekly brief template** — The sections leadership wants each week, and the facts that must be sourced.
- **Calendar and travel policy** — Booking rules, class of travel, notice, and what may be reserved without a person.
- **Spending authority** — Who may approve a booking or a purchase, and at what amount.
- **Who may speak for the company** — What an assistant or a draft may say, and what only a named person may send.
- **Confidential vs shareable** — What may appear in a brief or a task list, and what stays in a private note.
- **Decision log format** — How decisions are recorded, who is named, and where the log lives.
- **Signature and letterhead** — Official sign-off, letterhead, and when it is used.

A section is missing, received, or approved. Skills use it only after it is approved. Nothing is guessed to fill a gap.

## How the work runs

A six-step path, with an invented, labelled example for this department. Nothing in the example is a real company, person or number.

1. **Tell it what you need** — Say what you would like help with, or ask the AI to find repeatable work. It asks at most two follow-ups.
   - Example in: A person (invented) says what repeats in their week and which tools it lives in. An export of repetitive tasks is optional.
   - Example out: A short ranked list of repeatable work, each matched to a skill. The person chooses what to try first. Nothing is read or sent until they say yes.

2. **SOP intake** — Ask for the written office rules so briefs and bookings stay inside policy.
   - Example in: Request: inbox tags and response times; weekly brief template; calendar and travel policy; spending authority; what is confidential; signature and letterhead.
   - Example out: Received and approved: triage, brief, travel, spend, confidential, letterhead. Missing: who may speak for the company. Outbound mail in the owner's name stays on hold.

3. **Skill matching** — Match each task to a skill, and only run a skill once the SOP it needs is approved.
   - Example in: The three tasks plus SOP status.
   - Example out: inbox-triage-to-tasks, leadership-brief-builder and calendar-and-travel-coordinator are ready, and the skill itself sends or books nothing.

4. **Draft run** — The skill reads the approved SOP and the inbox, and produces a sorted list, which stays unsent until a person decides.
   - Example in: A morning inbox of 40 invented messages and the approved tags.
   - Example out: 12 to-do, 6 to read, 4 to delegate, 18 to file. Two look confidential and are listed for the owner only.

5. **Human approval** — The owner approves the task list and any booking or brief.
   - Example in: The sorted list and a draft brief.
   - Example out: Owner accepts the list, edits one priority. A train booking is approved under the spend limit. The skill itself booked nothing.

6. **Deploy** — Only approved items go out, and only through the people already agreed.
   - Example in: The approved task list and booking.
   - Example out: The owner (or an assistant they name) books the train and works the list. Mail in the owner's name still waits for the missing SOP.

<a id="inbox-triage-to-tasks"></a>
## Inbox triage to tasks

- **The problem:** Email decides the day instead of priorities.
- **What it eats:** Often 5 to 10 hours a week for leaders (planning assumption).
- **The outcome:** A short, ranked plan each morning; drafts ready.
- **What rollout looks like:** Week 1: use on an exported copy. Week 2: daily with review.
- **SOP this skill needs:** Inbox tags and response times; Confidential vs shareable; Decision log format
- **Who stays in control:** A person reads and sends every reply; tasks are only created in a tracker after approval.
- **Technical counterpart:** [inbox-triage-to-tasks](../technical/leadership.md#inbox-triage-to-tasks)

<a id="leadership-brief-builder"></a>
## Leadership brief builder

- **The problem:** Leaders ask for the same summary every week and it takes hours.
- **What it eats:** Often 3 to 6 hours a week (planning assumption).
- **The outcome:** A consistent one-page brief with decisions surfaced.
- **What rollout looks like:** Week 1: rebuild last week's brief. Week 2: live.
- **SOP this skill needs:** Weekly brief template; Confidential vs shareable; Decision log format
- **Who stays in control:** The brief owner approves it before it goes to anyone else.
- **Technical counterpart:** [leadership-brief-builder](../technical/leadership.md#leadership-brief-builder)

<a id="calendar-and-travel-coordinator"></a>
## Calendar and travel coordinator

- **The problem:** Scheduling and travel arrangements eat admin time.
- **What it eats:** Often 3 to 6 hours a week for an assistant or leader (planning assumption).
- **The outcome:** Ready options within minutes; humans approve and book.
- **What rollout looks like:** Week 1: propose only. Week 2: drafts for approval.
- **SOP this skill needs:** Calendar and travel policy; Spending authority; Signature and letterhead
- **Who stays in control:** A person approves every invitation sent and every booking or payment. This skill never books or pays.
- **Technical counterpart:** [calendar-and-travel-coordinator](../technical/leadership.md#calendar-and-travel-coordinator)

