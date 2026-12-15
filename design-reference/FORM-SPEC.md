# Tender form specification

Page: `/commercial-projects/#tender`. One form. It sits beside the headline so upload and the email alternative are in the opening screen. Proof sections follow, with a return link. The form is not repeated.

Banner, always visible: "Simulated enquiry. Nothing on this form is stored or sent. The live enquiry system is not connected in this reference."

Success is shown only after the checks pass and no reviewer failure is switched on. The success text says the acceptance is simulated.

## Fields

Asked first:

- Plans, optional. PDF, JPG, PNG, WEBP, DWG or ZIP. Up to 3 files, 20 MB each. These limits are proposed and still to confirm with the business.
- Tender link, optional. Must be an http or https URL if filled in.
- Name, required.
- Company, optional.
- Email, required.
- Site suburb or postcode, required.
- Project type, required: Office or retail fitout, Multi-residential, Other commercial.

Opened with "Add project details", all optional:

- Phone. If present, it must be an Australian mobile (04), landline (02, 03, 07, 08), 1300 or 1800 number, with or without a +61 prefix.
- Approximate area in m².
- Pricing due.
- Installation window.
- Finishes.
- Notes.

A price can be requested with no file and no link.

Email alternative and phone, above the form and again under the button: showroom@elfloors.com.au and 1300 45 11 32. A tender does not book a studio visit.

## Northern NSW

Postcodes 2477 to 2490 inclusive are treated as Northern NSW supply only. Checked against a G-NAF locality list: 2477 Alstonville and Wollongbar, 2478 Ballina, 2479 Bangalow, 2480 Lismore, 2481 Byron Bay, 2482 Mullumbimby, 2483 Ocean Shores and Brunswick Heads, 2484 Murwillumbah, 2485 Tweed Heads, 2486 Banora Point, 2487 Kingscliff, 2488 Cabarita Beach, 2489 Pottsville, 2490 Tumbulgum. Spot-checked against the Australia Post NSW delivery-area file dated 1 Sep 2026 for 2477, 2478, 2481 and 2490.

Suburb words without a postcode also switch the note: Byron, Suffolk Park, Ballina, Lennox, Lismore, Mullumbimby, Bangalow, Brunswick, Ocean Shores, Tweed, Kingscliff, Pottsville, Murwillumbah, Alstonville, Wollongbar, Cabarita, Casuarina, Banora, Fingal, Bogangar, Newrybar.

The note says supply only: materials for delivery, no installation, no site measure, no studio booking. Other answers stay in the fields. Postcodes outside that band are not auto-classified. The note tells the visitor that Gold Coast and Brisbane are the supply and install areas and that other postcodes are checked before pricing. Casino and the 2470 to 2474 band are in that manual-review group.

The event region is a coarse bucket only (northern_nsw, gold_coast for 4207 to 4230, brisbane for a rough south-east Queensland set, otherwise review or unspecified). It is not a published service map.

## States

- Default: short fields visible, extra details closed, reviewer checks closed.
- Inline errors: empty required fields, a bad email, a bad phone, a bad link, too many files, a disallowed type, a file over 20 MB. The status does not say the tender was accepted.
- Upload failure: reviewer check on, with a file attached. Status says the file did not go through. Name and the other fields stay. `upload_error` is recorded. `generate_lead` is not.
- Dropped connection: reviewer check on. Status says nothing was accepted. Fields stay.
- Slow connection: reviewer check on. The button reads "Sending..." and the result waits about 2.5 seconds.
- Success: status says simulated acceptance, and that no installation was booked. For a Northern NSW postcode it also says supply only. The button stays disabled so a second tap does not create a second lead.
- If upload failure is on and no file is attached, the form asks for a file and does not show success.

## Events

Pushed to `window.dataLayer` and copied into the on-page panel. No name, email, phone, company, filename, link or note.

- `tender_cta_click` with `location` (header, hero, menu, routes, close, sticky, case)
- `form_start` once, `form_variant: short_v1`
- `upload_success` with `file_count` and `region` when a valid file is part of an accepted simulation
- `upload_error` with `reason` `simulated_upload_failure` or `simulated_network`
- `phone_click`, `email_click`
- `generate_lead` once, `lead_type: commercial`, plus `region` and `form_variant`

A click is not a lead. The panel is the only destination. No analytics tag is loaded.
