/* Sponsorships page: form -> Patrick's OWN GHL inbound webhook + Cal.com booking.
   This is the ONLY place the lead destination and booking calendar live. */
(function () {
  'use strict';
  window.SPONSOR_CONFIG = Object.freeze({
    /* Leads POST here. Inbound webhook in Patrick's own GHL. */
    webhookUrl: "https://services.leadconnectorhq.com/hooks/h4YbAiXB6A5emuPy44rM/webhook-trigger/b760cc4b-315c-4ad8-9dd4-5c9d49e7d058",
    /* Cal.com booking link (synced to Patrick's Google calendar). The last part is the
       event's address in Cal.com. If it is ever renamed there, change it here too. */
    calLink: "blue-collar-media-group/rebuilt-consultation-call",
    calOrigin: "https://cal.com",
    brandColor: "#55dd5a",
    /* Where someone lands after they book. */
    thankYouUrl: "sponsorships-thank-you.html",
    metaPixelId: "1114565687751932",
    offerName: "2027 Sponsorship",
    leadSource: "Sponsorships Page",
    /* The levels the "Ask about" buttons can pass along with a lead. */
    levels: {
      spokesperson: "The Spokesperson ($5,000 a month)",
      headliner: "The Headliner ($3,500 a month)",
      supporter: "The Supporter ($1,500 a month)"
    },
    liveSubmissionsEnabled: true,
    requestTimeoutMs: 20000
  });
}());
