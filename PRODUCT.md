# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Film collectors and genre fans, aged 18 and over. They look for rare,
limited and special-edition physical releases of cult films. Their jobs on
the site:

- Browse and filter the catalogue by genre, subgenre, decade, rating and
  edition type.
- Read the detail of a release: bonus features, packaging, restoration and
  censorship history.
- Keep a wishlist (the "Collector's Vault") of releases to buy later.
- Rate releases and buy them through a short, secure checkout.

## Product Purpose

The Cult Film Club is an online shop for cult film releases on physical
media. It exists to give collectors one curated place to discover and buy
the editions that mainstream shops ignore. Success is a visitor who finds
a release they did not know about, saves or buys it, and comes back.

The live site is an example store built as a portfolio project. It is not
a trading business.

## Positioning

A curated catalogue for collectors, with collector detail (editions,
packaging, censorship history, bonus features) treated as first-class
information, ahead of price.

## Operating Context

- Django 5.2 templates, served from EC2. Media comes from CloudFront.
- Stripe checkout in GBP. Delivery is free above a threshold, otherwise a
  percentage of the order.
- django-allauth for sign-up and sign-in, with mandatory email
  verification.
- Staff manage releases and discount codes through on-site pages.
- A newsletter signup with a genre preference.

## Capabilities and Constraints

- Every existing feature and URL stays. Headings and marketing copy can be
  edited.
- All pages are in scope: home, releases, release detail, cart, checkout,
  account, about, contact, newsletter, allauth pages and error pages.
- The redesign adds a privacy policy, a cookie consent banner that blocks
  analytics until consent, Google Analytics, a sitemap and robots.txt.
- HTML, CSS and JavaScript stay in separate files.

## Brand Commitments

- Name: The Cult Film Club. Existing tagline: "Rewind the Past. Collect the
  Future." (editable).
- No fixed palette, typeface or logo. The current red and black on Raleway
  is not binding.
- No social media links. The site has no social accounts.

## Evidence on Hand

- Real release records with cover artwork, served from
  `media.cultfilmclub.dominicfrancis.co.uk`.
- Homepage banners and the holding image under the `site/` media prefix.
- There are no customer reviews, testimonials, press or sales figures. Do
  not invent any.
- The privacy policy names Dominic Francis as the data controller. No
  email address is published. The contact route for data requests is the
  site's contact form at `/contact/`.

## Product Principles

- The film leads. Cover art and collector detail come before chrome.
- Finding things is the core job. Filters and search stay fast and obvious.
- Checkout earns trust through plainness, not decoration.
- Say only what is true of an example shop. No fake urgency, stock or
  social proof.

## Accessibility & Inclusion

WCAG 2.1 AA, to the standard the doubleslash website-audit skill checks.
