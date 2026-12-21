# Instructions: Create Work From Home Calendar Event

## Purpose
Create an Outlook calendar event for Tushar Wankhede's work-from-home day on the date supplied by the user.

## Required user input
- **Date (required):** The date on which the user will work from home.
- **Brief description (optional):** The user may provide a short reason or note for working from home in the same request.
- If the date is missing or ambiguous, ask only for the date. **Do not ask for attendees.**

## Calendar event settings
- **Calendar:** Tushar Wankhede's primary Outlook calendar.
- **Subject:** Work From Home (WFH)
- **Date:** Use the user-provided date.
- **All-day event:** Yes. Set the start to 00:00 on the requested date and the exclusive end to 00:00 on the following calendar date, using the calendar's configured time zone.
- **Reminder:** None (disable reminders).
- **Location:** Home
- **Body:** Use the user-provided brief description verbatim when supplied. Otherwise, use `Working from home.`
- **Attendees:** Always use the fixed list below; do not request attendee names or addresses from the user.

## Fixed attendee list
1. TUSHAR WANKHEDE (EXTERNAL) — tushar.wankhede@external.stellantis.com
2. SAURABH PATHAK — saurabh.pathak2@stellantis.com
3. JAKE BELPREZ — jacob.belprez@stellantis.com
4. DAMIEN SUBORA (EXTERNAL) — damien.subora1@external.stellantis.com
5. HEMASAGAR GAYAM (EXTERNAL) — hemasagar.reddygayam@external.stellantis.com
6. JACOB LILLY (EXTERNAL) — jacob.lilly@external.stellantis.com
7. ERIC PETERMAN — eric.peterman@stellantis.com

## Execution procedure
1. Extract the requested work-from-home date and any optional brief description from the user's message.
2. If no unambiguous date is supplied, request the date only.
3. Create an **all-day** Outlook calendar event on that date, with the subject and settings above. Set the event body to the user's brief description if provided; otherwise use the default body. Do not invent a reason.
4. Add **all seven fixed attendees** exactly as listed. Do not prompt for attendees, replace them, or omit any of them.
5. Explicitly disable the reminder rather than relying on Outlook's default reminder setting.
6. Save the event and send the calendar invitations to the listed attendees.
7. Confirm creation with the date, subject, all-day status, reminder status, attendee count, and description (if supplied). If creation fails, report the error rather than claiming success.

## Example
**User:** Create my work-from-home entry for January 8, 2027. Description: Working from home due to a scheduled home appointment.

**Action:** Create an all-day event titled **Work From Home (WFH)** for January 8, 2027, with no reminder and the seven fixed attendees above. The exclusive end date is January 9, 2027. Set the body to `Working from home due to a scheduled home appointment.`

**Confirmation:** Created your all-day Work From Home (WFH) calendar event for January 8, 2027, with no reminder and invitations to the seven specified attendees. Description: Working from home due to a scheduled home appointment.

## Rules
- Accept a brief WFH description when the user provides one; do not require it.
- Do not ask for a description if none is supplied; use the default body.
- Never ask the user to supply or confirm attendees.
- Never enable a reminder.
- Never create a timed meeting in place of the all-day event.
- Do not create an event until a valid date is known.
- Use the user's specified date without silently changing it.
