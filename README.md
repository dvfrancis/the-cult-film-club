# The Cult Film Club

The Cult Film Club is a business-to-consumer (B2C) full stack e-commerce platform, built using these modern web technologies:

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Django](https://img.shields.io/badge/django-%23092E20.svg?style=for-the-badge&logo=django&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/postgres-%23316192.svg?style=for-the-badge&logo=postgresql&logoColor=white)
![HTML5](https://img.shields.io/badge/html5-%23E34F26.svg?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/css3-%231572B6.svg?style=for-the-badge&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/javascript-%23323330.svg?style=for-the-badge&logo=javascript&logoColor=%23F7DF1E)
![Amazon S3](https://img.shields.io/badge/Amazon%20S3-569A31?style=for-the-badge&logo=amazons3&logoColor=white)
![Amazon CloudFront](https://img.shields.io/badge/Amazon%20CloudFront-9D5025?style=for-the-badge&logo=amazoncloudfront&logoColor=white)
![Stripe](https://img.shields.io/badge/Stripe-626CD9?style=for-the-badge&logo=Stripe&logoColor=white)
![Amazon EC2](https://img.shields.io/badge/Amazon%20EC2-FF9900?style=for-the-badge&logo=amazonec2&logoColor=white)

## Overview

### Where Physical Media Reigns  

**Rewind the Past. Collect the Future.**  

Streaming might be convenient, but at **The Cult Film Club**, we believe that real movie lovers deserve more than temporary access. Digital films can vanish at the whim of licensing agreements, but physical media? That’s **<u>forever</u>.**  

We’re not just an e-commerce site — we’re a movement dedicated to preserving and celebrating cinema in tangible form. Whether it's obscure horror gems, arthouse oddities, midnight-movie madness, or beloved B-movie classics, **The Cult Film Club** is here to help you build a collection that lasts a lifetime.  

### Why Physical Media?  

With the rise of streaming, countless cult classics remain locked away, inaccessible or lost in the digital shuffle. At **The Cult Film Club**, we believe films should be **owned, not just borrowed** - ensuring that your favourite movies remain in your hands, not in the hands of corporations. No sudden removals. No low-bitrate compression. Just the purest cinematic experience, exactly as it was meant to be seen.

### What We Offer  

- **Curated Selection** – from ultra-rare finds to must-have classics, our shop is packed with DVDs, Blu-rays, and 4K releases tailored for serious collectors and passionate newcomers alike.  
- **Exclusive & Limited Editions** – discover collector’s items with special packaging, and releases you won’t find in mainstream retail stores.  
- **Wishlists** – Keep track of all those hidden gems with our fully customisable wishlists.  
- **Secure Shopping & Fast Delivery** – browse with ease, pay securely, and have your next cinematic obsession delivered straight to your door.  

### Features That Make Collecting Easier  

- **Comprehensive Product Catalogue** – a fully searchable database of cult films with detailed descriptions, pricing, and availability.  
- **User Accounts & Authentication** – secure user registration, customer order, and address management.  
- **Streamlined Shopping Experience** – cart management, discount codes, wish-list features, and free shipping for large orders.  
- **Robust Product Management** – inventory management, sales tracking, and seamless order fulfilment.  
- **Community Connection** – share your collection and discoveries with fellow fans across social media.  

### Join the Movement  

At its core, **The Cult Film Club** is built on a love of cinema that refuses to conform. Some films transcend simple entertainment; they provoke thought, spark discussion, and earn their place in history. **Physical media ensures that these treasures are never lost to the whims of streaming services.**  

For casual moviegoers curious about diving into the world of cult cinema, **this is your gateway**. For seasoned collectors, **this is your sanctuary**.  

**It’s time to take ownership of the movies you love**  

Welcome to **The Cult Film Club**, where films find their forever home.

---

### Site Preview

The site was redesigned in issue #106. The [Redesign](#redesign) section shows the home page before and after the redesign.

---

### Site Link

[live site]: https://cultfilmclub.dominicfrancis.co.uk
Amazon Web Services is the host of the [live site].

---

### GitHub Repository
[here]: https://github.com/dvfrancis/the-cult-film-club
The GitHub repository is [here].

---

### Redesign

Issue #106 replaced the visual design of all pages on the site. The functions, the URLs and the data did not change.

| Before | After |
|--------|-------|
| ![Home page before the redesign, desktop](docs/redesign/home-before-desktop.png) | ![Home page after the redesign, desktop](docs/redesign/home-after-desktop.png) |
| ![Home page before the redesign, mobile](docs/redesign/home-before-mobile.png) | ![Home page after the redesign, mobile](docs/redesign/home-after-mobile.png) |

The new design looks like a printed double-bill film poster:

- Two inks on cream paper. The inks are black and blood red.
- Display text in League Gothic. Body text in Archivo.
- Halftone screens and titles that are printed slightly out of register.
- Ticket stubs for prices, and rules and dotted lines for release details.

The redesign also added these items:

- A privacy policy at `/privacy/`.
- A cookie consent banner. Google Analytics loads only after the visitor accepts analytics cookies.
- A sitemap at `/sitemap.xml` and a `robots.txt` file for Google Search Console.
- A new 500 error page that does not use the database.

The redesign removed Bootstrap CSS and Font Awesome. The site now uses its own CSS files in `static/css/` and inline SVG icons. The form layout still uses the crispy-forms Bootstrap 5 template pack, and `static/css/components.css` styles its classes.

The screenshots in [Existing Features](#existing-features) show the original design. The text in that section is still correct for the functions of each page.

[Original README](docs/readme-original.md)

---

## Index

1. [Overview](#overview)
    1. [Site Preview](#site-preview)
    2. [Site Link](#site-link)
    3. [GitHub Repository](#github-repository)
    4. [Redesign](#redesign)
2. [User Experience Design](#user-experience-design)
    1. [Project Structure](#project-structure)
    2. [Strategy](#strategy)
        1. [Key Business Goals](#key-business-goals)
        2. [Key User Goals](#key-user-goals)
        3. [User Experience](#user-experience)
        4. [User Expectations](#user-expectations)
        5. [User Stories](#user-stories)
        6. [User Personas](#user-personas)
    3. [Scope](#scope)
        1. [Existing Features](#existing-features)
        2. [Future Features](#future-features)
    4. [Structure](#structure)
        1. [User Flow Diagram](#user-flow-diagram)
        2. [Database Architecture](#database-architecture)
        3. [Data Models](#data-models)
        4. [C R U D](#c-r-u-d)
    5. [Skeleton](#skeleton)
        1. [Wireframes](#wireframes)
            1. [Mobile](#mobile)
            2. [Tablet](#tablet)
            3. [Desktop](#desktop)
    6. [Surface](#surface)
        1. [Colours](#colours)
        2. [Typography](#typography)
        3. [Media](#media)
        4. [Content](#content)
3. [Testing](#testing)
4. [Technologies Used](#technologies-used)
    1. [Frontend](#frontend)
    2. [Backend](#backend)
    3. [Development Tools & IDEs](#development-tools--ides)
    4. [Version Control & Deployment](#version-control--deployment)
    5. [Design & Prototyping](#design--prototyping)
    6. [Browsers & Testing](#browsers--testing)
    7. [Code Validation](#code-validation)
    8. [Responsive Design & layout](#responsive-design--layout)
    9. [Image Resources & Management](#image-resources--management)
5. [Deployment](#deployment)
    1. [Database Creation and Management](#database-creation-and-management)
    2. [Deploying Locally](#deploying-locally)
    3. [Deploying Remotely](#deploying-remotely)
6. [Credits and References](#credits-and-references)
7. [Acknowledgements](#acknowledgements)

---

## User Experience Design

### Project Structure

---

For this project, I've chosen a non-standard folder structure that I believe is more effective and easier to navigate than the typical Django layout. All Django apps are organised within a dedicated subfolder named `apps`, inside the main project directory.

This approach keeps the project structure tidy, and makes it easier to locate and manage individual apps - resulting in a clearer and more maintainable codebase.

### Project Board

The entire implementation process was guided through a dedicated GitHub [project board](https://github.com/users/dvfrancis/projects/4) which was used to track tasks, feature additions, bugs, and user stories.

<details>
<summary>Click to view a screenshot of the project board</summary>
            
![Project board](assets/images/milestone-four-project-board-overview.webp)
</details>

Custom issue templates were also created to use during project development.

<details>
<summary>Click to view the custom issue templates</summary>
            
![Custom issue templates](assets/images/custom-issue-templates.png)
</details>

Each task was assigned to a milestone, with relevant labels and [MoSCoW](https://en.wikipedia.org/wiki/MoSCoW_method) categories.

<details>
<summary>Click to view the different milestones</summary>
            
![Project milestones](assets/images/project-milestones.png)
</details>

<details>
<summary>Click to view the project labels</summary>
            
![Project labels](assets/images/project-labels.png)
</details>

The MoSCoW project split was as follows:

| Type | Total | % Total |
| --- | --- | --- |
| Must Have | 54 | 57% |
| Should Have | 19 | 20% |
| Could Have | 4| 4% |
| Won't Have | 5 | 5% |
| Uncategorised | 13 | 14% |
| TOTALS | 95| 100% |

<details>
  <summary>Click to view a screenshot of a project task</summary>

  ![Project task](assets/images/milestone-four-project-board-task.webp)
</details>

---

### Strategy

---

#### Key Business Goals

- Grow a loyal customer base through brand identity, implementation of a wishlist system, and fostering an engaged community through ratings and reviews.
- Drive revenue through website sales by offering exclusive editions, optimised pricing strategies, and continual expansion of the core product catalogue.
- Improve shopping experience via an easy but secure checkout process, user interface optimisation, and fast and reliable shipping (including free delivery for large orders).
- Expand market reach and brand awareness through digital marketing and SEO practices, partnering with film distributors, and building a name in forums, on social media, and in film communities.
- Establish a sustainable business model through streamlined inventory management, cost-effective supply chain, and exploration of subscription models.

#### Key User Goals

- Discover and explore cult films via a curated collection, searchable by keyword / genre / format, learning about individual films through their detailed item information.
- Build a personal collection through purchase and by maintaining a wishlist that can be used to track special editions and other releases.
- Connect with other film enthusiasts by sharing film information on social media, and discovering hidden gems based on user ratings and reviews.
- Shop with confidence via a hassle-free checkout experience utilising a secure, reliable payment service.

#### User Experience

- Target audience may:
    - Be film enthusiasts (aged 18+) who appreciate unconventional, offbeat, and genre-defining films.
    - Include users who identify as a cult cinema enthusiast, serious / casual collector, fan of a specific genre, person driven by nostalgia, movie buff, social sharer, member of an alternative subculture communities.
    - Have an interest in rare or limited edition releases.
    - Value physical ownership over digital streaming.
    - Engage in movie discussions, reviews, and fan theories.
 
#### User Expectations

- A carefully curated, wide selection of authentic cult films, including rare editions.
- A smooth, engaging, and visually appealing browsing experience with intuitive navigation and comprehensive search / filtering functionality.
- Comprehensive and engaging product descriptions.
- Secure and hassle-free shopping experience with orders processed efficiently via a secure checkout.
- High-quality physical media, in a wide variety of formats, which are well-packaged (with a focus on film preservation), and include bonus content, and have collectible value.
- Community engagement and social features allow users to share discoveries, recommend, and discuss films with others.
- Reliable customer service through responsive support, and efficient handling of returns and refunds.

#### User Stories

##### First time visitor goals

First-time visitors to The Cult Film Club will likely have different goals compared to returning customers or seasoned collectors:

- "What is The Cult Film Club about?”
- "What films are available?"
- “Which films are classed as 'Cult Classics'?”
- "How much do different films cost?"
- “Does the website accept discount codes?”
- "How do other users of the site rate the films?"
        
##### Returning visitor goals

Returning visitors to The Cult Film Club will likely have already explored the site, so their goals will be more focused on engagement, purchases, and expanding their collection:
    
- “What new films are available?”
- "Is it possible to bookmark films for later purchase?"
- "How do I share my favourite films with others?"
- "How do I pay for my purchases?"
- "Where can I see a list of my orders?"
    
##### Frequent visitor goals

Frequent visitors to The Cult Film Club will have more refined goals than first-time or returning visitors. These users are highly engaged and probably see the site as their go-to destination for cult cinema:
    
- "Are there any special, or limited editions available?"
- "How many copies are available of a particular film?"
- "Does my order qualify for free shipping?"
- "Do you have a website newsletter I can join?"

#### User Personas

#### User 1

Male, aged 48, life-long film enthusiast with a deep passion for cult cinema. He owns a large collection of films and wants to better track upcoming releases and items on his wishlist:

“As a dedicated collector, I want to find rare and exclusive releases so that I can expand my collection with unique items.”

##### Acceptance Criteria

- Users can filter products by limited edition, collector’s sets, and special packaging ([see issue #67](https://github.com/dvfrancis/the-cult-film-club/issues/67)).
- Detailed descriptions include bonus features, remastered quality, and exclusive content ([see issue #68](https://github.com/dvfrancis/the-cult-film-club/issues/68)).
- Users receive notifications for pre-orders and restocks of highly sought-after films ([see issue #69](https://github.com/dvfrancis/the-cult-film-club/issues/69)).
    
##### Tasks

- Implement a filtering system for exclusive releases, special packaging, and remastered editions.
- Add detailed information about each release, including bonus features and collector’s notes.
- Set up an email newsletter to inform users of latest releases, and items being restocked.

#### User 2

Female, aged 32, devoted to a specific genre. Frustrated when cult subgenres are ignored and wants better curation for niche categories:

“As a horror/sci-fi/arthouse enthusiast, I want deep-cut recommendations so that I can discover obscure films in my favourite genre.”

##### Acceptance Criteria

- Users can filter by specific subgenres (for example, “Grindhouse”, “Psychological Horror", or “Surreal Sci-Fi”) ([see issue #70](https://github.com/dvfrancis/the-cult-film-club/issues/70)).
- Users can filter films by decade (for example, 1970s) ([see issue #71](https://github.com/dvfrancis/the-cult-film-club/issues/71)).
- Users can sign up to a genre-specific newsletter that highlights rare or obscure films ([see issue #72](https://github.com/dvfrancis/the-cult-film-club/issues/72)).
    
##### Tasks

- Implement a subgenre-based filtering system for deep-cut movie discovery.
- Implement a decade-based filter for users to explore films by era.
- Add ability to select a genre when signing up for the website newsletter.

#### User 3

Male, aged 29, wants to move away from streaming services and embrace physical media. Frustrated when streaming services remove or censor films, but needs educating about formats, restoration quality, and the benefits of physical media:

“As a film collector moving away from streaming, I want to build a physical media library so that I can ensure my favourite movies don’t become unavailable.”

##### Acceptance Criteria

- An about page explains the benefits of physical media, over streaming ([see issue #73](https://github.com/dvfrancis/the-cult-film-club/issues/73)).
- Users can create wishlists to track films they plan to own ([see issue #74](https://github.com/dvfrancis/the-cult-film-club/issues/74)).
- Releases highlight whether a film was / has been censored ([see issue #75](https://github.com/dvfrancis/the-cult-film-club/issues/75)).
    
##### Tasks

- Write and design an informational about page.
- Develop a wishlist system for tracking future purchases.
- Ensure film listings clearly highlight where films have been previously censored.

#### User 4

Male, aged 22, loves discussing his favourite films in cult film communities. Wants an easy way to share information to social media, and cheaper pricing options (not interested in collector editions):

“As a social film enthusiast, I want to share my favourite discoveries so that I can introduce my friends to cult cinema.”

##### Acceptance Criteria

- Users can share film listings directly to any social media platform ([see issue #78](https://github.com/dvfrancis/the-cult-film-club/issues/78)).
- Users can rate any film on the website ([see issue #77](https://github.com/dvfrancis/the-cult-film-club/issues/77)).
- Users can sort and filter by price and film rating ([see issue #76](https://github.com/dvfrancis/the-cult-film-club/issues/76)).
    
##### Tasks

- Implement social media sharing buttons for easy film recommendations.
- Develop a rating system so users can leave feedback. 
- Add filtering / sorting by price and film rating.

---

### Scope

---

#### Existing Features

- The screenshots in this section show the design before the redesign in issue #106. Refer to the [Redesign](#redesign) section for the current design.

- All screenshots (unless stated otherwise) are from the website's desktop version. There may be some slight stylistic changes compared with the live site, due to alterations made while the site was being documented (which has taken several weeks to complete).

- General

    - The site should be responsive and adapt seamlessly to various screen sizes.
    - The site should include a recognisable favicon displayed in the browser tab. This favicon will also appear alongside the bookmarked link, helping users easily identify the site among other bookmarks.

        <details>
        <summary>Click to view a preview of the site favicon</summary>
            
        ![Website favicon](assets/images/favicon.png)
        </details>

##### Base Template (base.html)

- The `base.html` file contains the site header and footer, and is shared amongst all pages on the site.

- Header
    
    <details>
    <summary>Click to view how the site header appears on a desktop device</summary>
            
    ![Desktop website header](assets/images/desktop-website-header.webp)
    </details>

    <details>
    <summary>Click to see how the site header appears on a mobile device</summary>
            
    ![Mobile website header](assets/images/mobile-website-header.webp)
    </details>

    - The header stays fixed at the top of the page, giving users continuous access to the navigation bar. This ensures easy site navigation at all times. The high contrast between the header and text improves readability while maintaining a sleek, modern look.
    - The website name is placed in the header, reinforcing the brand's presence and helping users instantly recognize the site.
    - Navigation links are clearly visible, making it simple for visitors to find and explore key sections of the site:
        - *Home* - return to the homepage and access main site features.
        - *Films* - browse and view available films.
        - *Explore* - filter films based on various criteria for better discovery:
            - Rating (Low-High) - sorts films from lowest to highest rating.
            - Rating (High-Low) - sorts films from highest to lowest rating.
            - Price (Low-High) - sorts films from lowest to highest price.
            - Price (High-Low) - sorts films from highest to lowest price.
            - Copies (Low-High) - sorts films by the number of available copies (low-high).
            - Copies (High-Low) - sorts films by the number of available copies (high-low).
            - Director (A-Z) - sorts films alphabetically by director's last name.
            - Director (Z-A) - sorts films in reverse alphabetical order by director's last name.
        - *Account* - access account settings and manage user profile:
            - **When logged out**:
                - Register - create a new account to use all aspects of the site.
                - Login - sign in to access user account.
            - **When logged in**:
                - My profile - view and edit user profile details, orders, and wishlist.
                - Logout - sign out of user account.
            - **When an account with superuser privileges is logged in**:
                - Product management - add, edit, and delete products available on the site.
                - Discount codes - add, edit, and delete user discount codes.
                - My profile - view and edit user profile details, orders, and wishlist.
                - Logout - sign out of user account.

    <details>
    <summary>Click to view the navigation bar's Explore submenu</summary>
            
    ![Navigation bar Explore submenu](assets/images/explore-submenu.png)
    </details>

    <details>
    <summary>Click to view the navigation bar when a user is logged out</summary>
            
    ![Navigation bar when a user is logged out](assets/images/nav-bar-when-user-logged-out.webp)
    </details>

    <details>
    <summary>Click to view the navigation bar when a user is logged in</summary>
            
    ![Navigation bar when a user is logged in](assets/images/nav-bar-when-user-logged-in.webp)
    </details>
    
    <details>
    <summary>Click to view the navigation bar when an account with superuser privileges is logged in</summary>
            
    ![Navigation bar when an account with superuser privileges is logged in](assets/images/nav-bar-when-superuser-logged-in.webp)
    </details>

- Footer

    - The footer stays fixed at the bottom of every screen, always appearing below the site’s content.
    - It includes links to the about, contact, and newsletter signup pages, alongside links to the site's social media properties, and copyright information.

    <details>
    <summary>Click to view how the site footer appears on a desktop device.</summary>
            
    ![Desktop website footer](assets/images/desktop-website-footer.webp)
    </details>

    <details>
    <summary>Click to see how the site footer appears on a mobile device</summary>
            
    ![Mobile website footer](assets/images/mobile-website-footer.webp)
    </details>

##### Custom Error Pages

- The site has four custom error pages which are styled to match the rest of the site, and give users a more streamlined experience.

###### 400 error page (bad_request.html)

- This page handles bad request errors, and renders a custom 400 error page.

    <details>
    <summary>Click to view the 400 error page</summary>
            
    ![400 error page](assets/images/custom-400-error-page.webp)
    </details>

###### 403 error page (permission_denied.html)

- This view handles permission denied errors and renders a custom 403 error page.

    <details>
    <summary>Click to view the 403 error page</summary>
            
    ![403 error page](assets/images/custom-403-error-page.webp)
    </details>

###### 404 error page (page_not_found.html)

- This page handles 'page not found' errors and renders a custom 404 error page.

    <details>
    <summary>Click to view the 404 error page</summary>
            
    ![404 error page](assets/images/custom-404-error-page.webp)
    </details>

###### 500 error page (server_error.html)

- This page handles server errors and renders a custom 500 error page.

    <details>
    <summary>Click to view the 500 error page</summary>
            
    ![500 error page](assets/images/custom-500-error-page.webp)
    </details>

##### Home (index.html)

- The homepage provides an overview of The Cult Film Club store, offering an introduction for new visitors and background information for those unfamiliar with the brand.
- The hero section at the top of the page showcases the latest releases and pre-orders, giving visitors immediate access to new and upcoming films for purchase.
- Further down the page, a curated selection of other available film releases is presented randomly, encouraging exploration of more of the titles available for purchase.

<details>
<summary>Click to view the home page</summary>
            
![Website home page](assets/images/website-home.webp)
</details>

##### Film Releases (releases.html)

- The film releases page shows a card grid of all film releases available in the store, which can be filtered by genre, subgenre, director, and decade of release.
- Each release card shows:
    - Featured image.
    - Title.
    - Average user rating.
    - Director.
    - Year of release.
    - Price
    - In Stock / Low Stock / Out of Stock indicators (that are colour coded green, yellow, and red, respectively)
- There is also breadcrumb navigation to allow quick navigation between the different pages of film releases.

<details>
<summary>Click to view the film releases page</summary>
            
![Film releases page](assets/images/film-releases-page.webp)
</details>

##### Film Release Details (release_details.html)

- The film release details page provides details of a specific film release, when that release is clicked.
- It shows:
    - All release images, with the featured image shown first.
    - Film title.
    - Genre(s) and Subgenre(s)
    - Average user rating, calculated from all ratings submitted by website users.
    - Price.
    - Total number of copies available (which is colour coded). Stock levels are adjusted automatically upon successful checkout.
    - Quantity to add does not allow a zero to be entered (and defaults to one copy, if a zero is entered). If a user attempts to purchase more copies than are available it defaults to the maximum number of copies available.
    - Description.
    - Special features.
    - Production details.
    - User reviews.
    - When the user is logged in:
        - Add / Edit user rating.
        - Add to wishlist button (shown beneath the quantity controls).

<details>
<summary>Click to view the film release details page (when a user is logged in)</summary>
            
![Film release details page (user logged in)](assets/images/film-release-details-page-logged-in.png)
</details>

<details>
<summary>Click to view the film release details page (when a user is logged out)</summary>
            
![Film release details page (user logged out)](assets/images/film-release-details-page.webp)
</details>

##### Product Management (product_management.html)

- Only users with superuser privileges are able to access this, and associated pages.
- All existing film releases are shown on this page, with associated buttons linking to the `edit_release.html`, `delete_release.html`, and `manage_images.html` pages.
- New film releases can be added via the 'Add New Release' accordion button on this page.
- Images associated with film releases are managed separately via the `manage_images.html` page

<details>
<summary>Click to view the top part of the product management page</summary>
            
![Product management page](assets/images/product-management-page.webp)
</details>

<details>
<summary>Click to view the add release form</summary>
            
![Add release form](assets/images/add-release-form.webp)
</details>

##### Edit Film Release (edit_release.html)

- Film releases can be edited via this page.

<details>
<summary>Click to view the film release edit page</summary>
            
![Film release edit page](assets/images/edit-film-release.webp)
</details>

##### Delete Film Release (delete_release.html)

- This confirmation page is shown when selecting a film release to delete. 

<details>
<summary>Click to view the film release deletion page</summary>
            
![Film release deletion page](assets/images/delete-film-release.webp)
</details>

##### Manage Film Release Images (manage_images.html)

- Allows film release images to be added, edited, and deleted.
- The featured image display a 'Featured' badge to make it easier to identify.
- A 'Delete' button on an image allows it to be removed entirely.

<details>
<summary>Click to view the manage images page</summary>
            
![Manage images page](assets/images/manage-images.webp)
</details>

##### Edit Film Release Images (edit_image.html)

- This page allows the image to be replaced, or its caption amended, and is accessible via a button shown on the image, on the manage_images.html page.

<details>
<summary>Click to view the edit image page</summary>
            
![Edit image page](assets/images/edit-image.webp)
</details>

##### Discount Codes Management (discount_codes.html)

- Only users with superuser privileges are able to access this, and associated pages.
- It displays information on all discount codes created.
- Each discount code consists of the:
    - Discount codeword.
    - Discount percentage.
    - Valid from date.
    - Valid to date.
    - Active status (which is indicated via a green / red colour-coded badge).
- You can also add new discount codes via the form on this page.

<details>
<summary>Click to view the desktop version of the discount codes page</summary>
            
![Desktop discount codes page](assets/images/discount-codes-page.webp)
</details>

<details>
<summary>Click to view the mobile version of the discount codes page</summary>
            
![Mobile discount codes page](assets/images/discount-codes-mobile-page.webp)
</details>

##### Edit Discount Code (edit_discount_code.html)

- Discount codes can be edited via this page.

<details>
<summary>Click to view the discount code edit page</summary>
            
![Discount code edit page](assets/images/edit-discount-code.webp)
</details>

##### Delete Discount Code (delete_discount_code.html)

- This confirmation page is shown when selecting a discount code to delete. 

<details>
<summary>Click to view the discount code deletion page</summary>
            
![Discount code deletion page](assets/images/delete-discount-code.webp)
</details>

##### Shopping Cart (cart.html)

- This page will only be shown once a user is logged into their account.
- The cart shows items selected for purchase, with the ability to increase / decrease the number of items or remove it entirely from the cart.
- Validation on the quantity field prevents users entering a zero (it defaults to one copy, if a zero is entered) or trying to buy more copies than are available (when it defaults to the maximum number of copies available).
- When removing an item, if it’s the last item in the cart, the user is automatically redirected to the home page.
- The shopping cart shows order item(s):
    - Image.
    - Title.
    - Price.
    - Quantity.
    - Subtotal.
    - Delivery cost.
    - Total.
    - How much more needs to be purchased to qualify for free delivery
- Users can also add a valid, active discount code to the order, to receive the associated discount on their order.
- Webhooks are used to process customer orders.
- The shopping cart is cleared if the user logs out before checkout, or when the order is successful.
- On the mobile view of the shopping cart, the film release image is not displayed, to save space.

<details>
<summary>Click to view the shopping cart page without any items</summary>
            
![Empty shopping cart page](assets/images/empty-shopping-cart-page.webp)
</details>

<details>
<summary>Click to view the shopping cart page with items</summary>
            
![Shopping cart page](assets/images/shopping-cart-page.webp)
</details>

<details>
<summary>Click to view the mobile version of the shopping cart page with items</summary>
            
![Mobile shopping cart page](assets/images/mobile-shopping-cart-page.webp)
</details>

##### Checkout (checkout.html)

- The checkout page is only displayed for logged in users (and a logged out user is prompted to login, when moving to checkout on an order).
- It shows an order summary, including:
    - Image.
    - Title.
    - Price.
    - Subtotal.
    - Delivery cost.
    - Total.
- User details are automatically completed based on the logged in user’s profile and default address:
    - Name.
    - Email.
    - Telephone number.
    - Address:
        - Street Address 1
        - Street Address 2
        - City.
        - County.
        - Postcode.
        - Country.
- Payment card details are entered via the payment card field.
- The amount to be charged to the user's card is displayed beneath the payment card field.
- Payment is not be processed unless all required fields have been completed, and error messages are shown to highlight any errors.

<details>
<summary>Click to view the checkout page</summary>
            
![Checkout page](assets/images/checkout-page.webp)
</details>

<details>
<summary>Click to view the payment processing page</summary>
            
![Payment processing page](assets/images/payment-processing-page.webp)
</details>

##### Checkout Success (checkout_success.html)

- This is displayed when an order has been placed, and payment has been taken.
- It shows:
    - Order number.
    - Order date.
    - Item ordered.
    - Full name.
    - Full address.
    - Subtotal.
    - Delivery cost (with any discount).
    - Total cost.

<details>
<summary>Click to view the checkout success page</summary>
            
![Checkout success page](assets/images/checkout-success.webp)
</details>

##### Order Confirmation (order_details.html)

- When clicking on the link to an order in the user profile account page, a summary of the order is presented showing the following information:
    - Order number.
    - Date of order.
    - Name.
    - Email address.
    - Phone number.
    - Order delivery address.
    - Item(s) ordered.
    - Subtotal.
    - Delivery cost (with any discount).
    - Total cost.

<details>
<summary>Click to view the order confirmation page</summary>
            
![Order confirmation page](assets/images/order-confirmation.webp)
</details>

##### User Profile (account.html)

- This page encompasses several different aspects of the user website experience, and contains the following information:
    - Username as part of the “`<username>`’s Profile” title.
    - Email address.
    - Profile picture.
    - The ability to upload / replace a user profile picture.
- Addresses:
    - Allows users to add multiple addresses, choose between them, and set one as the default (which will appear as the address when ordering an item).
    - Users can also update or delete any or all addresses.
- Order history:
    - Displays a list of previous orders with a link to order_details.html that shows the specific order information.
- Wishlist:
    - Users can create as many wishlists as they require, and these can be selected via a drop-down menu.
    - Each wishlist shows a list of releases the user has added to that wishlist.
    - Each entry shows the title, any notes added, a priority badge, and the total number in stock.
    - A user can directly add an item (or multiples thereof) by clicking the 'Buy' button (this then removes it from the wishlist).
    - Users can remove an item by clicking the 'Remove' button.
    - There is also a form to be able to add a release directly to the wishlist with any notes and priority.
    - Any or all wishlists can be deleted, if desired.

<details>
<summary>Click to view the user profile page</summary>
            
![User profile page](assets/images/user-profile-page.webp)
</details>

##### About (about.html)

- Informational page explaining the advantages of owning physical media and the website’s ethos.

<details>
<summary>Click to view the about page</summary>
            
![About page](assets/images/about-page.webp)
</details>

##### Contact (contact_us.html)

- Users can contact the website via this contact page.

<details>
<summary>Click to view the contact page</summary>
            
![Contact page](assets/images/contact-page.webp)
</details>

##### Newsletter (newsletter.html)

- Allows a user to signup to the website newsletter, and specify specific genres of interest, to receive a regular email with content tailored to their tastes.

<details>
<summary>Click to view the newsletter signup page</summary>
            
![Newsletter signup page](assets/images/newsletter-signup.webp)
</details>

##### Newsletter Preferences (edit_newsletter_preferences.html)

- Allows a user to adjust their newsletter preferences, by updating their selection of genres.

<details>
<summary>Click to view the newsletter preferences page</summary>
            
![Newsletter preferences page](assets/images/newsletter-preferences.webp)
</details>

##### Newsletter Unsubscribe (unsubscribe.html)

- When a user enters their account email address they will receive an unsubscribe link via email.

<details>
<summary>Click to view the newsletter unsubscribe page</summary>
            
![Newsletter unsubscribe page](assets/images/newsletter-unsubscribe.webp)
</details>

##### Allauth 

- Allauth pages were provided as part of the plugin, but have been styled to fit with the rest of the site.

###### Signup (signup.html)

- Enables a user to create their own account that allows them to access all features of the website.

<details>
<summary>Click to view the signup page</summary>
            
![Signup page](assets/images/signup-page.webp)
</details>

###### Login (login.html)

- Allows a user to login to the website, access their account, and use all site features. 

<details>
<summary>Click to view the login page</summary>
            
![Login page](assets/images/login-page.webp)
</details>

###### Password Reset (password_reset.html)

- When a user enters their account email address they will receive a password reset link via email.

<details>
<summary>Click to view the password reset page</summary>
            
![Password reset page](assets/images/password-reset-page.webp)
</details>

###### Logout (logout.html)

- This page logs a user out of their user account.

<details>
<summary>Click to view the logout page</summary>
            
![Logout page](assets/images/logout-page.webp)
</details>


#### Future Features

- These features were identified as desirable for the site, but were not implemented due to project time constraints.

|Item|Description|
| ------------- | ------------- |
| Django admin portal customisation | Adjust the style and content of the portal to fit better with the site |
| Newsletter subscriptions | Although the site takes user's details for a newsletter, the newsletter itself is not actually produced so this functionality would be nice to implement |
| User forum | Implementing a user forum would help build a sense of community on the site |
| Loyalty points | Allow users to collect points when buying items, and then redeem them against future purchases |
| Alternative shipping types and providers | Give users the option to choose what type of shipping they'd like and also the shipping provider |

---

### Structure

---

#### User Flow Diagram

<details>
<summary>Click to view the user flow diagram</summary>

![User flow diagram](documentation/flowcharts/user-flow-diagram.webp)
</details>

Routes through the site can be compulsory or optional, as shown on the user flow diagram.

#### Database Architecture

<details>
<summary>Click to view the entity relationship diagram (ERD)</summary>

![The Cult Film Club's ERD](documentation/flowcharts/erd.webp)
</details>

[Figma](https://www.figma.com/) was used to create the ERD, and [PostgreSQL](https://www.postgresql.org) was the database format used for the site. 

#### Data Models

1. **Django User Model**

Django's User model was used for the creation of user accounts (and this is further extended by Profile).

|Description|Key Type|Name|Field Type|Validation|
| ------------- | ------------- | ------------- | ------------- | ------------- |
|Username|Key|`username`|CharField|*Django ensures `username` is unique and limited to 150 characters*
|Password|Key|`password`|CharField|*Django provides built-in validation for `password`, which can be customised via settings.py*
|First Name|Key|`first_name`|CharField|*Django ensures `first_name` is limited to 150 characters*
|Last Name|Key|`last_name`|CharField|*Django ensures `last_name` is limited to 150 characters*
|Email address|Key|`email`|EmailField|*Django provides built-in validation for `email`*

2. **Profile**

This is a custom model that extends Django's User model by adding additional fields.

|Description|Key|Name|Field Type|Validation|
| ------------- | ------------- | ------------- | ------------- | ------------- |
|User|Foreign|`user`|CharField|*Linked to the `User` model, in a one-to-one relationship* `on_delete=models.CASCADE, related_name='profile'`
|Photograph|Key|`photograph`|ImageField|`upload_to='profiles/', default='site/placeholder', blank=True, null=False`

Meta classes used `verbose_name = "Profile", verbose_name_plural = "Profiles"`

3. **Address**

This is a custom model that stores the user's addresses.

|Description|Key|Name|Field Type|Validation|
| ------------- | ------------- | ------------- | ------------- | ------------- |
|User|Foreign|`user`|CharField|*Linked to the `User` model, in a one-to-many relationship* `on_delete=models.CASCADE, related_name='address'`
|First Line|Key|`first_line`|CharField|`max_length=100`
|Second Line|Key|`second_line`|CharField|`max_length=100, blank=True, null=True`
|City|Key|`city`|CharField|`max_length=50`
|County|Key|`county`|CharField|`max_length=50, blank=True, null=True`
|Postcode|Key|`postcode`|CharField|`max_length=10`
|Country|Key|`country`|CountryField|
|Phone Number|Key|`phone_number`|CharField|`max_length=20, blank=True, null=True`
|Default Address|Key|`default_address`|BooleanField|`default=False, blank=True, null=False`
|Label|Key|`label`|CharField|`max_length=15, blank=False, help_text="For example, 'Home' or 'Work'"`

`save` is a custom method that sets all other addresses for this user to `default_address=False` whenever any address's `default_address` is set to True.

Meta classes used `verbose_name = "Address", verbose_name_plural = "Addresses"`

4. **Wishlist**

This is a custom model that stores the user's wishlist items.

|Description|Key|Name|Field Type|Validation|
| ------------- | ------------- | ------------- | ------------- | ------------- |
|User|Foreign|`user`|CharField|*Linked to the `User` model, in a one-to-many relationship* `on_delete=models.CASCADE, related_name='wishlists'`
|Release Title|ManytoMany|`title`|CharField|*Linked to the `Releases` model, `through='WishlistItem'`, in a many-to-many relationship* `related_name='wishlists'`
|Name|Key|`name`|CharField|`max_length=100, default="My Wishlist"`
|Creation Date|Key|`created_at`|DateTimeField|`auto_now_add=True`

Meta classes used `verbose_name = "Wishlist", verbose_name_plural = "Wishlists", constraints = [UniqueConstraint(fields=['user'], name='unique_user_wishlist')]`

5. **WishlistItem**

This is a custom model that acts as an intermediate between the `Wishlist` and `Release` models, and stores additional information about each item added to the wishlist.

|Description|Key|Name|Field Type|Validation|
| ------------- | ------------- | ------------- | ------------- | ------------- |
|Wishlist|Foreign|`wishlist`|CharField|*Linked to the `Wishlist` model, in a many-to-many relationship* `on_delete=models.CASCADE`
|Release Title|Foreign|`title`|CharField|*Linked to the `Releases` model, in a many-to-many relationship* `on_delete=models.CASCADE`
|Date Added|Key|`date_added`|DateTimeField|`auto_now_add=True`
|Notes|Key|`notes`|CKEditor5Field|`max_length=1000, blank=True, null=True`
|Priority|Key|`priority`|CharField|`max_length=10, choices=PriorityLevel.choices, default=PriorityLevel.MEDIUM`

`class PriorityLevel(models.TextChoices):
    HIGH = "High", "High"
    MEDIUM = "Medium", "Medium"
    LOW = "Low", "Low"`

Meta classes used `verbose_name = "Wishlist Item", verbose_name_plural = "Wishlist Items"`

6. **Releases**

This is a custom model that stores details of all films being sold on the site.

|Description|Key|Name|Field Type|Validation|
| ------------- | ------------- | ------------- | ------------- | ------------- |
|Release Title|Key|`title`|CharField|`max_length=100, blank=False, null=False`
|Release Date|Key|`release_date`|DateField|`blank=False, null=False`
|Director|Key|`director`|CharField|`max_length=100, blank=True, null=True`
|Description|Key|`description`|CKEditor5Field|`max_length=1000, blank=True, null=True`
|Genre|Key|`genre`|CharField|`max_length=50, blank=True, null=True`
|Subgenre|Key|`subgenre`|CharField|`max_length=50, blank=True, null=True`
|Resolution|Key|`resolution`|CharField|`max_length=10, blank=True, null=True`
|Special Features|Key|`special_features`|CKEditor5Field|`max_length=2000, blank=True, null=True`
|Edition|Key|`edition`|CharField|`max_length=50, blank=True, null=True`
|Censor Status|Key|`censor_status`|CharField|`max_length=500, blank=True, null=True`
|Packaging|Key|`packaging`|CharField|`max_length=500, blank=True, null=True`
|Copies Available|Key|`copies_available`|IntegerField|`blank=False, null=False, default=1`
|Price|Key|`price`|DecimalField|`max_digits=10, decimal_place=2, blank=False, null=False`

`average_rating` is an additional property calculated from entries of the Rating model, and added to `Releases` using the `@property` syntax.

`featured_image` is an additional property calculated to easily access featured images, and added to `Releases` using the `@property` syntax.

Meta classes used `verbose_name = "Release", verbose_name_plural = "Releases"`

7. **Rating**

This is a custom model that stores film ratings.

|Description|Key|Name|Field Type|Validation|
| ------------- | ------------- | ------------- | ------------- | ------------- |
|User|Foreign|`user`|CharField|*Linked to the `User` model, in a one-to-one relationship* `on_delete=models.CASCADE, related_name='ratings'`
|Release Title|Foreign|`title`|CharField|*Linked to the `Releases` model, in a one-to-one relationship* `on_delete=models.CASCADE, related_name='ratings'`
|Rating|Key|`rating`|IntegerField|`validators=[MinValueValidator(1), MaxValueValidator(5)], blank=False, null=False`
|Review|Key|`review`|CKEditorField|`max_length=1500, blank=True, null=True`
|Date Added|Key|`date_added`|DateTimeField|`auto_now_add=True, blank=False, null=False`

Meta classes used `verbose_name = "Rating", verbose_name_plural = "Ratings", unique_together = (('user', 'title'),)`

8. **Images**

This is a custom model that stores images related to films.

|Description|Key|Name|Field Type|Validation|
| ------------- | ------------- | ------------- | ------------- | ------------- |
|Release Title|Foreign|`title`|CharField|*Linked to the `Releases` model, in a many-to-many relationship* `on_delete=models.CASCADE, related_name='releases'`
|Image|Key|`image`|ImageField|`upload_to='releases/', default='site/holding_image', blank=True, null=False`
|Caption|Key|`caption`|CharField|`max_length=200, blank=True, null=True`
|Date Added|Key|`date_added`|DateTimeField|`auto_now_add=True, blank=False, null=False`
|Featured Image?|Key|`is_featured`|BooleanField|`verbose_name='Featured Image', default=False, blank=False, null=False`

`save` is a custom method to ensure each release only has one featured image, and that it is set as the default displayed when viewing releases via `releases.html` and `release_details`

Meta classes used `verbose_name = "Image", verbose_name_plural = "Images"`

9. **Order**

This is a custom model representing a customer's order.

|Description|Key|Name|Field Type|Validation|
| ------------- | ------------- | ------------- | ------------- | ------------- |
|Order Number|Key|`order_number`|CharField|`max_length=32, null=False, editable=False, unique=True, help_text="Unique order identifier`
|User Profile|Foreign|`user_profile`|CharField|*Linked to the `Profile` model, in a many-to-one relationship* `on_delete=models.SET_NULL, null=True, blank=True, related_name='orders', help_text="Profile of user who placed the order (optional)"`
|Full Name|Key|`full_name`|CharField|`max_length=50, null=False, blank=False`
|Email|Key|`email`|EmailField|`max_length=254, null=False, blank=False`
|Phone Number|Key|`phone_number`|CharField|`max_length=20, null=False, blank=False`
|Country|Key|`country`|CountryField|`blank_label="Country *", null=False, blank=False
|Postcode|Key|`postcode`|CharField|`max_length=20, null=True, blank=True`
|Town / City|Key|`town_or_city`|CharField|`max_length=40, null=False, blank=False`
|Street Address 1|Key|`street_address1`|CharField|`max_length=80, null=False, blank=False`
|Street Address 2|Key|`street_address2`|CharField|`max_length=80, null=False, blank=False`
|County|Key|`county`|CharField|`max_length=80, null=True, blank=True`
|Date|Key|`date`|DateTimeField|`auto_now_add=True`
|Delivery Cost|Key|`delivery_cost`|DecimalField|`max_digits=6, decimal_places=2, null=False, default=Decimal('0.00')`
|Subtotal|Key|`subtotal`|DecimalField|`max_digits=10, decimal_places=2, null=False, default=Decimal('0.00')`
|Total|Key|`total`|DecimalField|`max_digits=10, decimal_places=2, null=False, default=Decimal('0.00')`
|Original Bag|Key|`original_bag`|TextField|`null=False, blank=False, default=''`
|Stripe PID|Key|`stripe_pid`|CharField|`max_length=254, null=False, blank=False, default='', unique=True, help_text="Stripe Payment Intent ID"`
|Discount|Key|`discount`|DecimalField|`max_digits=6, decimal_places=2, default=Decimal('0.00'), help_text="Discount amount subtracted form total"`
|Discount Code|Key|`discount_code`|CharField|`max_length=50, blank=False, null=True, help_text="Code for applied discount (if any)"`

`_generate_order_number` is a private custom method for automatically generating a random order number.

`update_total` is a custom method for updating subtotal / delivery costs / total when items added to the order.

`save` is a custom method for overriding save to generate an order number, if not set.

10. **OrderLineItem**

This is a custom model that acts as an intermediate between the `Order` and `Release` models, and stores additional information about each item added to an order.

|Description|Key|Name|Field Type|Validation|
| ------------- | ------------- | ------------- | ------------- | ------------- |
|Order|Foreign|`order`|CharField|*Linked to the `Order` model, in a many-to-one relationship* `null=False, blank=False, on_delete=models.CASCADE, related_name='lineitems'`
|Release|Foreign|`release`|CharField|*Linked to the `Release` model, in a many-to-one relationship* `null=False, blank=False, on_delete=models.CASCADE`
|Quantity|Key|`quantity`|PositiveIntegerField|`null=False, blank=False, default=1, help_text="Quantity of this release in the order"
|LineItem Total|Key|`lineitem_total`|DecimalField|`max_digits=6, decimal_places=2, null=False, blank=False, editable-=False, help_text="Total price for this line item (price * quantity)"`

`save` is a custom method for calculating the lineitem total and updating the related order total on save.

11. **DiscountCode**

This is a custom model that stores discount codes.

|Description|Key|Name|Field Type|Validation|
| ------------- | ------------- | ------------- | ------------- | ------------- |
|Code|Key|`code`|CharField|`max_length=50, unique=True`
|Discount Percentage|Key|`percent`|PositiveIntegerField|`help_text="Discount percent (For example, 10 fo 10%)"`
|Valid From|Key|`valid_from`|DateField|`help_text="Start date (DD-MM-YYYY)"`
|Valid To|Key|`valid_to`|DateField|`help_text="End date (DD-MM-YYYY)"`
|Is It Active?|Key|`is_active`|BooleanField|`default=True`

`is_valid` is a custom method for calculating if the discount code is currently valid.

12. **Contact**

This is a custom model that stores messages sent via the site contact form.

|Description|Key|Name|Field Type|Validation|
| ------------- | ------------- | ------------- | ------------- | ------------- |
|Created|Key|`created`|DateTimeField|`auto_now_add=True, help_text="Timestamp when the message was created"`
|First Name|Key|`first_name`|CharField|`max_length=50, blank=False, null=False, help_text="First name of the sender"`
|Last Name|Key|`last_name`|CharField|`max_length=50, blank=False, null=False, help_text="Last name of the sender"`
|Email|Key|`email`|EmailField|`validators=[validate_email], blank=False, null=False, help_text="Email address of the sender"`
|Message|Key|`message`|CKEditor5Field|`max_length=1000, blank=True, null=False, help_text="Message content"`

Meta classes used `verbose_name = "Message", verbose_name_plural = "Messages", ordering = ['-created']`

13. **Newsletter**

This is a custom model that stores email subscriber details.

|Description|Key|Name|Field Type|Validation|
| ------------- | ------------- | ------------- | ------------- | ------------- |
|Email|Key|`email`|EmailField|`unique=True, help_text="Subscriber's email address"`
|Genres|Key|`genres`|CharField|`max_length=500, blank=True, help_text="Comma-separated list of preferred genres"`
|Joining Date|Key|`date_joined`|DateTimeField|`auto_now_add=True, help_text="Timestamp when the subscription was created"`
|Unsubscribe Token|Key|`unsubscribe_token`|UUIDField|`default=uuid.uuid4, editable=False, unique=True, help_text="Token used to securely unsubscribe via email link"`

Meta classes used `verbose_name = "Subscriber", verbose_name_plural = "Subscribers", ordering = ['-date_joined']`

#### C R U D

Create, Read, Update, and Delete (CRUD) capabilities for each database model are shown in the following table. I believe this demonstrates that full CRUD has been achieved across the project:

| **MODEL** | **CREATE** | **READ** | **UPDATE** | **DELETE**  |
|-----------|-------------|-------|------------|----------|
| *User*| Create a user account | View user account | Update user account | Delete user account (and all associated data) |
| *Profile* | Create a user profile (automatically created when creating a user) | View profile details | Update profile picture | Delete profile picture |
| *Address* | Add an address | View an address | Update an address | Delete an address |
| *Wishlist* | Create a wishlist | View a wishlist | Edit a wishlist | Delete a wishlist |
| *WishlistItem* | Add an item to a wishlist | View a wishlist item | Edit a wishlist item | Delete an item from a wishlist |
| *Rating* | Add rating / review | View rating / review | Update rating / review | Delete rating / review |
| *Releases* | Add a release | View a release | Edit a release | Delete a release |
| *Images* | Add an image | View an image | Edit an image | Delete an image|
| *DiscountCode* | Create discount code | View discount code | Edit a discount code | Delete a discount code |
| *Order* | Create an order | View an order | Not applicable - completed orders are not editable | Not applicable - completed orders are not deletable (unless the account itself is deleted) |
| *OrderlineItem* | Add an item(s) to the cart | View item(s) in the cart | Update item(s) quantity in the cart | Delete item(s) from the cart |
| *Contact* | Create a message | Not applicable - messages are one way | Not applicable - messages are final | Not applicable - messages are final |
| *Newsletter* | User subscribes | User views their subscription preferences | User edits their subscription preferences | User unsubscribes from the newsletter |

---

### Skeleton

---

#### Wireframes

My initial wireframe concepts for website pages are shown below. During development, numerous additional pages were created beyond these initial designs, including a product management interface, user profile section, and various administrative features. While these additional pages are not represented in the original wireframes, they all maintained consistent design principles and structural elements established in these foundational layouts.

#### Mobile

Click to view the [mobile wireframes](documentation/wireframes/wireframes-mobile.pdf).

#### Tablet

Click to view the [tablet wireframes](documentation/wireframes/wireframes-tablet.pdf).

#### Desktop

Click to view the [desktop wireframes](documentation/wireframes/wireframes-desktop.pdf).

---

### Surface

---

The redesign in issue #106 gives the site the look of a printed double-bill film poster. The site prints in two inks on cream paper. Halftone screens, rules and ticket stubs replace cards and shadows.

Pages that sell, such as the home page and the release pages, use the full poster style. Pages for tasks, such as the basket, the checkout and the staff pages, use the same inks and type with less decoration. The design tokens are in `static/css/tokens.css`.

#### Colours

The site uses two inks on one paper colour. All colours are in `static/css/tokens.css`.

| Name | Value | Use |
|------|-------|-----|
| Stock | `#ece0c4` | Page background (cream paper) |
| Ink | `#17120f` | Text, rules and dark panels |
| Blood | `#b8141b` | Calls to action, accents and red panels |

Other tones are tints of the ink. Red text is never put on black, because that pair has low contrast.

The colour scheme before the redesign is in the [Original README](docs/readme-original.md).

#### Typography

The site uses two fonts from [Google Fonts](https://fonts.google.com):

- [League Gothic](https://fonts.google.com/specimen/League+Gothic) for display text, such as titles and headings.
- [Archivo](https://fonts.google.com/specimen/Archivo) for body text, labels and buttons. The site uses its width axis for condensed labels.

#### Media

- Images used on the website are stored in a private [Amazon S3](https://aws.amazon.com/s3/) bucket and served through [Amazon CloudFront](https://aws.amazon.com/cloudfront/) at `media.cultfilmclub.dominicfrancis.co.uk`. They were previously hosted on Cloudinary.

- The images used by the README.md and TESTING.md documents are stored in the project's [GitHub repository](https://github.com/dvfrancis/the-cult-film-club).

- User profile images were generated using AI from [This Person Does Not Exist](https://thispersondoesnotexist.com/), a website that creates random, anonymous facial images.

- The following images are only used when no film release or user profile image is available:

    - Film release holding image - [Film release holding image](https://media.cultfilmclub.dominicfrancis.co.uk/site/holding_image)
    - User profile placeholder image - [Avatars...](https://depositphotos.com/vector/avatars-characters-or-profile-pictures-72611267.html)

- Film release images were obtained from the following sources:

| Film Release | Image Source |
|--------------|--------------|
| A Bay of Blood | [TMDB](https://image.tmdb.org/t/p/original/cTqmAcZwaEY609QDCLpgBlwijn9.jpg) |
| Altered States | [TMDB](https://image.tmdb.org/t/p/original/8BATrghiOSFOtcpg2j2hZSHm6pm.jpg) |
| Alucarda | [MoviePosterDB](https://www.movieposterdb.com/alucarda-la-hija-de-las-tinieblas-i75666/7fdc228e) |
| Angst | [TMDB](https://image.tmdb.org/t/p/original/7a4EHUOmvfY0jZTHA7qlOCGO9gv.jpg) |
| Audition | [TMDB](https://image.tmdb.org/t/p/original/381efRw5TlwSD598QdiKUTQYr5p.jpg) |
| Basket Case | [TMDB](https://image.tmdb.org/t/p/original/ciyzEBzJ1TnafkgGXr6DqEVh1wk.jpg) |
| Battle Royale | [TMDB](https://image.tmdb.org/t/p/original/gFX7NuBUeKysOB9nEzRqVpHNT32.jpg) |
| Begotten | [TMDB](https://image.tmdb.org/t/p/original/rvgYcVToOHe0gKWtF3mz6SvM4Aw.jpg) |
| Beyond the Black Rainbow | [Posteritati](https://posteritati.com/poster/3113/beyond-the-black-rainbow-2012-us-one-sheet-poster) |
| Black Moon | [TMDB](https://image.tmdb.org/t/p/original/9jjA9yK30Hm0sNcmuXJH5ZjQYkW.jpg) |
| Black Sunday | [TMDB](https://image.tmdb.org/t/p/original/kVsJ1boOC8xlT4zdTAgWy5aX3tA.jpg) |
| Blood Feast | [Pinterest](https://uk.pinterest.com/pin/425308758556456996/) |
| Bloodsucking Freaks | [Posterazzi](https://www.posterazzi.com/bloodsucking-freaks-movie-poster-print-11-x-17-item-movgj8306/) |
| Blue Velvet | [Posterazzi](https://www.posterazzi.com/blue-velvet-movie-poster-print-27-x-40-item-movcb84083/) |
| Brazil | [TMDB](https://image.tmdb.org/t/p/original/2w09J0KUnVtJvqPYu8N63XjAyCR.jpg) |
| Café Flesh | [Kinorium](https://en.kinorium.com/77118/) |
| Cannibal Holocaust | [Google Play](https://play.google.com/store/movies/details/Cannibal_Holocaust?id=ALb32E7CetU.P&hl=en_ZA) |
| Cemetery Man | [TMDB](https://image.tmdb.org/t/p/original/cI5AV3jCuxmoQp0N7Z16SI2b7Xk.jpg) |
| Combat Shock | [TMDB](https://image.tmdb.org/t/p/original/oCGUSrJVVjFPwkxcdVnOa7880S.jpg) |
| Dagon | [TMDB](https://image.tmdb.org/t/p/original/8S648eMKObi8ERFS7cSYDocxSaZ.jpg) |
| Daisies | [TMDB](https://image.tmdb.org/t/p/original/8sxMhdn3i1Pn8OlGCBBjr9rjP1y.jpg) |
| Dark Star | [IMDB](https://www.imdb.com/title/tt0069945/mediaviewer/rm50669825/?ref_=tt_ov_i) |
| Daughters of Darkness | [TMDB](https://image.tmdb.org/t/p/original/w6669wTC2x3WtBveKEBv04y70fh.jpg) |
| Dead Alive (Braindead) | [Posteritati](https://posteritati.com/poster/56358/braindead-1992-us-one-sheet-poster) |
| Dead Heat | [TMDB](https://image.tmdb.org/t/p/original/xHWJRIyo24AkqR54Y7ajSnvubFo.jpg) |
| Dead Ringers | [TMDB](https://image.tmdb.org/t/p/original/ofXwDfM8uYAaftD7cBPcIWdCpMn.jpg) |
| Deadbeat at Dawn | [TMDB](https://image.tmdb.org/t/p/original/kluZtCctdRCshmndqOEa9JToz77.jpg) |
| Death Laid an Egg | [TMDB](https://image.tmdb.org/t/p/original/mTNQrflCUiyQSCFQegeVGeRPVi2.jpg) |
| Deathdream | [Screen Anarchy](https://screenanarchy.com/2020/10/70s-rewind-deathdream-nightmares-are-made-of-this.html) |
| Deep End | [Posterazzi](https://www.posterazzi.com/deep-end-movie-poster-print-11-x-17-item-movib84204/) |
| Deep Red | [TMDB](https://image.tmdb.org/t/p/original/wq7RxV5gMvgO0EKeWpNhegnpJBh.jpg) |
| Donnie Darko | [TMDB](https://image.tmdb.org/t/p/original/1YjDHBC4v2O7IQDKYAiM8fOxzf3.jpg) |
| Dust Devil | [Black Horror Movies](https://www.blackhorrormovies.com/dustdevil/) |
| Eating Raoul | [Original Film Art](https://www.originalfilmart.co.uk/products/eating-raoul-1982?shpxid=6cfcec60-c549-4553-8afc-8f6c859079db) |
| El Topo | [Etsy](https://www.etsy.com/listing/804492064/el-topo-original-vintage-film-poster) |
| Enter the Void | [Posteritati](https://posteritati.com/poster/9334/enter-the-void-2010-us-one-sheet-poster) |
| Eraserhead | [Criterion](https://www.criterion.com/films/28382-eraserhead) |
| Evil Dead Trap | [TMDB](https://image.tmdb.org/t/p/original/nI2k8yNXy6S1Dc7Evx4C2TJj847.jpg) |
| Faces of Death | [TMDB](https://image.tmdb.org/t/p/original/fhHzqDrdHLqjawXLXoV3w4FDOUd.jpg) |
| Fantastic Planet | [TMDB](https://image.tmdb.org/t/p/original/prq0j1S0K07UjwLZLF6oMGflRUI.jpg) |
| Fear and Loathing in Las Vegas | [TMDB](https://image.tmdb.org/t/p/original/tisNLcMkxryU2zxhi0PiyDFqhm0.jpg) |
| Female Prisoner #701: Scorpion | [Wikipedia](https://en.wikipedia.org/wiki/Female_Prisoner_701:_Scorpion#/media/File:Female_Prisoner_701-Scorpion.jpg) |
| Female Trouble | [TMDB](https://image.tmdb.org/t/p/original/cqhIufhoORDMuFKEinV1IIYUBxD.jpg) |
| Forbidden Zone | [TMDB](https://image.tmdb.org/t/p/original/9mS7Q9VBkH8yGrIvajxzRUNEAEE.jpg) |
| Ganja & Hess | [Fonts in Use](https://fontsinuse.com/uses/35912/ganja-and-hess-1973-movie-logo-and-poster#zoom-2) |
| Girly | [IMDB](https://www.imdb.com/title/tt0064704/mediaviewer/rm1744182784/?ref_=tt_ov_i) |
| Goke, Body Snatcher from Hell | [Wikipedia](https://en.wikipedia.org/wiki/Goke,_Body_Snatcher_from_Hell#/media/File:Goke-japanese-poster.jpg) |
| Gozu | [eBay](https://www.ebay.com/itm/321422219138) |
| Gummo | [Posteritati](https://posteritati.com/poster/12548/gummo-1997-us-one-sheet-poster) |
| Hardware | [Google Images](https://encrypted-tbn1.gstatic.com/images?q=tbn:ANd9GcSLbT4DsdOxCiYOhJNASW9vhNxn9_CyH1skrttLVZblZHdw1w7E) |
| Henry: Portrait of a Serial Killer | [TMDB](https://image.tmdb.org/t/p/original/diVMzTarVLgjc3jyODyhZMadfwD.jpg) |
| House | [Posteritati](https://posteritati.com/poster/55015/house-r2010-us-one-sheet-poster) |
| House of 1000 Corpses | [TMDB](https://image.tmdb.org/t/p/original/29c2qgXmSREosLBevOILEuMWzQC.jpg) |
| I Spit on Your Grave | [Amazon UK](https://www.amazon.co.uk/Spit-Your-Grave-Gunter-Kleeman/dp/B09LZ2D2FN) |
| I Stand Alone | [TMDB](https://image.tmdb.org/t/p/original/4kMB2AAcDQ5diRuh7NTxuS90bx7.jpg) |
| Ichi the Killer | [Etsy](https://www.etsy.com/listing/1595354017/ichi-the-killer-movie-poster-takashi) |
| In a Glass Cage | [Amazon UK](https://www.amazon.co.uk/Glass-Cage-DVD-Region-NTSC/dp/B005DKS220) |
| Kuroneko | [TMDB](https://image.tmdb.org/t/p/original/wrubQdcygoi1gDCtKNL9ERQLN3u.jpg) |
| Let the Right One In | [IMDB](https://www.imdb.com/title/tt1139797/) |
| Let's Scare Jessica to Death | [TMDB](https://image.tmdb.org/t/p/original/vR8H0KSUYptRjheMjysyidpbPSP.jpg) |
| Liquid Sky | [IMDB](https://www.imdb.com/title/tt0085852/) |
| Man Bites Dog | [Amazon UK](https://www.amazon.co.uk/Cest-Arrive-Pres-Chez-Bites/dp/B008GHJ578) |
| Mandy | [IMDB](https://www.imdb.com/title/tt6998518/) |
| Maniac | [TMDB](https://image.tmdb.org/t/p/original/aKIBqbUZAEwOML4oMMjZS7m4Gvj.jpg) |
| Manos: The Hands of Fate | [TMDB](https://image.tmdb.org/t/p/original/aJZsXdJWgtVCSE3SOcOkMPNpbkV.jpg) |
| Martin | [IMDB](https://www.imdb.com/title/tt0077914/) |
| Mondo Cane | [Wikipedia](https://en.wikipedia.org/wiki/Mondo_Cane#/media/File:Mondo_cane_poster.jpg) |
| Ms. 45 | [Wikipedia](https://en.wikipedia.org/wiki/Ms_.45#/media/File:Ms._45_Poster.jpg) |
| Naked Lunch | [IMDB](https://www.imdb.com/title/tt0102511/) |
| Nekromantik | [Shudder](https://www.shudder.com/movies/watch/nekromantik/f692cf11058f012f) |
| Nightbreed | [Rotten Tomatoes](https://www.rottentomatoes.com/m/nightbreed) |
| Onibaba | [Criterion](https://www.criterion.com/films/665-onibaba) |
| Paris, Texas | [IMDB](https://www.imdb.com/title/tt0087884/) |
| Peeping Tom | [IMDB](https://www.imdb.com/title/tt0054167/) |
| Phantom of the Paradise | [IMDB](https://www.imdb.com/title/tt0071994/) |
| Phase IV | [IMDB](https://www.imdb.com/title/tt0070531/) |
| Pink Flamingos | [IMDB](https://www.imdb.com/title/tt0069089/) |
| Pinocchio’s Revenge | [IMDB](https://www.imdb.com/title/tt0117342/) |
| Possession | [Reddit](https://www.reddit.com/r/iwatchedanoldmovie/comments/1dx63oc/possession_1981/) |
| Q: The Winged Serpent | [IMDB](https://www.imdb.com/title/tt0084556/) |
| Re-Animator | [IMDB](https://www.imdb.com/title/tt0089885/) |
| Repo Man | [IMDB](https://www.imdb.com/title/tt0087995/) |
| Riki-Oh: The Story of Ricky | [IMDB](https://www.imdb.com/title/tt0102293/) |
| Rubber | [IMDB](https://www.imdb.com/title/tt1612774/) |
| Rubin & Ed | [Plex](https://watch.plex.tv/en-GB/movie/rubin-and-ed) |
| Salò, or the 120 Days of Sodom | [X (Twitter)](https://x.com/rvnrizky/status/1768477655861784998) |
| Santa Sangre | [IMDB](https://www.imdb.com/title/tt0098253/) |
| Scanners | [IMDB](https://www.imdb.com/title/tt0081455/) |
| Seconds | [IMDB](https://www.imdb.com/title/tt0060955/) |
| Shogun Assassin | [IMDB](https://www.imdb.com/title/tt0081506/) |
| Singapore Sling | [IMDB](https://www.imdb.com/title/tt0100623/) |
| Society | [IMDB](https://www.imdb.com/title/tt0098354/) |
| Spider Baby | [IMDB](https://www.imdb.com/title/tt0058606/) |
| Street Trash | [IMDB](https://www.imdb.com/title/tt0094057/) |
| Suspiria | [IMDB](https://www.imdb.com/title/tt0076786/) |
| Sweet Movie | [IMDB](https://www.imdb.com/title/tt0072235/) |
| Tetsuo: The Iron Man | [IMDB](https://www.imdb.com/title/tt0096251/) |
| The Baby | [IMDB](https://www.imdb.com/title/tt0069754/) |
| The Beyond | [IMDB](https://www.imdb.com/title/tt0082307/) |
| The Brood | [IMDB](https://www.imdb.com/title/tt0078908/) |
| The Burning | [IMDB](https://www.imdb.com/title/tt0082118/) |
| The Cell | [IMDB](https://www.imdb.com/title/tt0209958/) |
| The Cook, the Thief, His Wife & Her Lover | [IMDB](https://www.imdb.com/title/tt0097108/) |
| The Devils | [IMDB](https://www.imdb.com/title/tt0066993/) |
| The Driller Killer | [IMDB](https://www.imdb.com/title/tt0079082/) |
| The Forbidden Room | [IMDB](https://www.imdb.com/title/tt3066630/) |
| The Funhouse | [IMDB](https://www.imdb.com/title/tt0082427/) |
| The Greasy Strangler | [IMDB](https://www.imdb.com/title/tt4381236/) |
| The Happiness of the Katakuris | [IMDB](https://www.imdb.com/title/tt0304262/) |
| The Holy Mountain | [IMDB](https://www.imdb.com/title/tt0071615/) |
| The Hourglass Sanatorium | [IMDB](https://www.imdb.com/title/tt0070628/) |
| The House by the Cemetery | [IMDB](https://www.imdb.com/title/tt0082966/) |
| The House That Jack Built | [IMDB](https://www.imdb.com/title/tt4003440/) |
| The Howling | [IMDB](https://www.imdb.com/title/tt0082533/) |
| The Keep | [Via Vision](https://viavision.com.au/shop/the-keep-1983-cross-replica-limited-edition-4k-uhd-2-disc-blu-ray-cd-imprint-collection-438/) |
| The Last House on the Left | [Wikipedia](https://en.wikipedia.org/wiki/The_Last_House_on_the_Left) |
| The Last Wave | [IMDB](https://www.imdb.com/title/tt0076299/) |
| The Legend of the Holy Drinker | [IMDB](https://www.imdb.com/title/tt0095513/) |
| The Love Witch | [IMDB](https://www.imdb.com/title/tt3908142/) |
| The Man Who Fell to Earth | [IMDB](https://www.imdb.com/title/tt0074851/) |
| The Naked Lunch | [IMDB](https://www.imdb.com/title/tt0102511/) |
| The Night of the Hunter | [IMDB](https://www.imdb.com/title/tt0048424/) |
| The Ninth Configuration | [IMDB](https://www.imdb.com/title/tt0081237/) |
| The Paperhouse | [IMDB](https://www.imdb.com/title/tt0098061/) |
| The Quatermass Experiment | [Hammer Films](https://hammerfilms.com/products/the-quatermass-xperiment-limited-collectors-edition) |
| The Reflecting Skin | [IMDB](https://www.imdb.com/title/tt0100469/) |
| The Shout | [IMDB](https://www.imdb.com/title/tt0078259/) |
| The Strange Color of Your Body's Tears | [IMDB](https://www.imdb.com/title/tt2733258/) |
| The Strange Vice of Mrs. Wardh | [IMDB](https://www.imdb.com/title/tt0066412/) |
| The Stuff | [IMDB](https://www.imdb.com/title/tt0090094/) |
| The Texas Chainsaw Massacre | [IMDB](https://www.imdb.com/title/tt0072271/) |
| The Texas Chainsaw Massacre 2 | [IMDB](https://www.imdb.com/title/tt0092076/) |
| The Thing | [IMDB](https://www.imdb.com/title/tt0084787/) |
| The Toxic Avenger | [IMDB](https://www.imdb.com/title/tt0090190/) |
| The Visitor | [IMDB](https://www.imdb.com/title/tt0080100/) |
| The Warriors | [IMDB](https://www.imdb.com/title/tt0080120/) |
| The Wicker Man | [IMDB](https://www.imdb.com/title/tt0070917/) |
| The Wicker Tree | [IMDB](https://www.imdb.com/title/tt0323808/) |
| The Witch Who Came from the Sea | [IMDB](https://www.imdb.com/title/tt0075433/) |
| They Live | [IMDB](https://www.imdb.com/title/tt0096256/) |
| Thundercrack! | [Grand Illusion Cinema](https://grandillusioncinema.org/film/thundercrack/) |
| Time Bandits | [IMDB](https://www.imdb.com/title/tt0081633/) |
| Tokyo Drifter | [Criterion](https://www.criterion.com/films/577-tokyo-drifter) |
| Tokyo Gore Police | [IMDB](https://www.imdb.com/title/tt1183732/) |
| Tourist Trap | [101 Films](https://101-films-store.com/collections/black-label/products/tourist-trap) |
| Valerie and Her Week of Wonders | [IMDB](https://www.imdb.com/title/tt0066516/) |
| Vampyros Lesbos | [IMDB](https://www.imdb.com/title/tt0066380/) |
| Videodrome | [IMDB](https://www.imdb.com/title/tt0086541/) |
| Wake in Fright | [Rotten Tomatoes](https://www.rottentomatoes.com/m/wake_in_fright) |
| Who Can Kill a Child? | [IMDB](https://www.imdb.com/title/tt0075462/) |
| Wild at Heart | [IMDB](https://www.imdb.com/title/tt0100935/) |
| Xtro | [IMDB](https://www.imdb.com/title/tt0086610/) |
| Zardoz | [IMDB](https://www.imdb.com/title/tt0070948/) |

#### Content

Initial content for this site was created, in part, by using [Microsoft CoPilot](https://copilot.microsoft.com/), which served as a helpful starting point. I thoroughly reviewed and refined the generated material to ensure it matched the site’s tone, style, and requirements.

Additionally, CoPilot was also used to compile a comprehensive list of films, which I carefully curated and edited to maintain accuracy and relevance.

All other material on the site was created independently by myself to provide a fully tailored and authentic experience.

---

### Testing

---

- Please refer to [TESTING.md](TESTING.md) for details.

---

### Technologies Used

---

#### Frontend

| Tool / Technology | Description |
|-------------------|-------------|
| [HTML](https://en.wikipedia.org/wiki/HTML) | The standard markup language used to structure content on the web. |
| [CSS](https://en.wikipedia.org/wiki/CSS) | Stylesheet language responsible for the visual presentation and layout of web pages. |
| [JavaScript](https://en.wikipedia.org/wiki/JavaScript) | Programming language that enables interactive and dynamic features on websites. |
| [crispy-bootstrap5](https://github.com/django-crispy-forms/crispy-bootstrap5) | Template pack for django-crispy-forms. It gives the form markup. The site's own CSS styles it. |
| [Google Fonts](https://fonts.google.com/) | Extensive library of free, open-source web fonts for enhanced typography. |
| Inline SVG icons | The icons are SVG files in `templates/includes/icon.html`. They replace FontAwesome. |
| [Font Joy](https://fontjoy.com/) | Tool that generates harmonious font pairings for improved typography. |
| [Markdown](https://en.wikipedia.org/wiki/Markdown) | Lightweight markup language for creating formatted text using a plain-text editor. |
| [Markdown Cheatsheet](https://github.com/im-luka/markdown-cheatsheet?tab=readme-ov-file#user-content-fnref-see-9a8706b544a1a3c855dd33d5106ad53f) | The only Markdown cheatsheet you need |
| [CKEditor](https://ckeditor.com) | WYSIWYG editor for Python and Django |

#### Backend

| Tool / Technology | Description |
|-------------------|-------------|
| [Python](https://www.python.org/) | Versatile programming language used primarily for backend web development. |
| [Django](https://www.djangoproject.com/) | High-level Python web framework that encourages rapid development and clean design. |
| [PostgreSQL](https://www.postgresql.org/) | Powerful, open-source relational database system used for storing website data. |
| [Django allauth](https://docs.allauth.org/en/latest/) | Integrated authentication system for Django |

#### Development Tools & IDEs

| Tool / Technology | Description |
|-------------------|-------------|
| [Visual Studio Code](https://code.visualstudio.com/) | Lightweight, extensible code editor with powerful features and integrations. |
| [Beautify](https://marketplace.visualstudio.com/items/?itemName=HookyQR.beautify) | VS Code extension that formats and beautifies source code automatically. |
| [Code Spell Checker](https://marketplace.visualstudio.com/items/?itemName=streetsidesoftware.code-spell-checker) | Spell checking plugin for VS Code to catch common typos and errors. |
| [GitHub Copilot](https://marketplace.visualstudio.com/items/?itemName=GitHub.copilot) | AI pair programmer plugin for VS Code offering code suggestions and completions. |
| [Flake8](https://marketplace.visualstudio.com/items/?itemName=ms-python.flake8) | Python linter extension for VS Code ensuring code quality and style adherence. |

#### Version Control & Deployment

| Tool / Technology | Description |
|-------------------|-------------|
| [GitHub](https://github.com/) | Cloud-based platform for version control and collaborative code management using Git. |
| [Amazon EC2](https://aws.amazon.com/ec2/) | Virtual server hosting the application, deployed to automatically on merge. |
| [AWS Systems Manager](https://aws.amazon.com/systems-manager/) | Runs the deploy script on the instance and stores its configuration. |
| [Amazon SES](https://aws.amazon.com/ses/) | Sends transactional email. |

#### Design & Prototyping

| Tool / Technology | Description |
|-------------------|-------------|
| [Figma](https://www.figma.com/) | Collaborative interface design tool used for creating wireframes, prototypes, and diagrams. |
| [Sarah Renae Clarke's Colour Catalogue V2](https://sarahrenaeclark.com/color-palettes/) | Curated collection of harmonious color palettes for design inspiration. |
| [This Person Does Not Exist](https://thispersondoesnotexist.com/) | AI-generated realistic human faces for use in design and testing. |
| [Shields.io](https://github.com/badges/shields) | Badges for GitHub readme pages |

#### Browsers & Testing

| Tool / Technology | Description |
|-------------------|-------------|
| [Google Chrome](https://www.google.co.uk/chrome/) | Widely used web browser for development testing and previews. |
| [Microsoft Edge](https://www.microsoft.com/en-gb/edge/) | Chromium-based browser for cross-platform testing and compatibility checks. |
| [Firefox](https://www.mozilla.org/en-GB/firefox/new/) | Open-source browser used for development testing and debugging. |
| [Opera](https://www.opera.com/) | Alternative web browser supporting advanced features and responsive testing. |
| [Safari](https://www.apple.com/uk/safari/) | Apple’s default browser used for macOS and iOS compatibility testing. |
| [Google Chrome Developer Tools](https://developer.chrome.com/docs/devtools/) | Built-in browser tools for debugging, profiling, and optimizing websites; includes [Lighthouse](https://developer.chrome.com/docs/lighthouse/overview/) for performance audits. |
| [GoFullPage](https://gofullpage.com/) | Browser extension for capturing full-page screenshots (not supported on Firefox). |
| [Responsive Viewer](https://chromewebstore.google.com/detail/responsive-viewer/inmopeiepgfljkpkidclfgbgbmfcennb?hl=en) | Chrome extension for testing website layouts on multiple screen sizes simultaneously. |

#### Code Validation

| Tool / Technology | Description |
|-------------------|-------------|
| [W3C HTML Checker](https://validator.w3.org/) | Official tool for validating HTML code against web standards. |
| [W3C CSS Checker](https://jigsaw.w3.org/css-validator/) | Validator for checking CSS code compliance and correctness. |
| [JSHint](https://jshint.com/) | Static code analysis tool for identifying errors and potential problems in JavaScript. |
| [Code Institute Python Linter](https://pep8ci.herokuapp.com/) | Online tool for checking Python code style and adherence to PEP 8 guidelines. |
| [Web Accessibility Evaluation Tool (WAVE)](https://wave.webaim.org/) | Tool for evaluating website accessibility compliance and identifying issues. |

#### Responsive Design & Layout

| Tool / Technology | Description |
|-------------------|-------------|
| [Responsive Web Design Checker](https://responsivedesignchecker.com/) | Online service to test website responsiveness across multiple device sizes. |
| [CSS Tools: Reset CSS](https://meyerweb.com/eric/tools/css/reset/) | CSS snippet to remove default browser styling and ensure consistent layout. |
| [Website Mock-up Generator](https://websitemockupgenerator.com/) | Tool for creating realistic previews of websites on various devices. |
| [Materialize CSS Sticky Footer](https://materializecss.com/footer.html) | How to create a sticky footer |

#### Image Resources & Management

| Tool / Technology | Description |
|-------------------|-------------|
| [Deposit Photos](https://depositphotos.com/) | Stock photography website providing royalty-free images. |
| [Free Convert WebP Converter](https://www.freeconvert.com/webp-converter) | Online converter to transform images into the optimized WebP format. |
| [Pixillion Image Converter Software](https://www.nchsoftware.com/imageconverter/index.html?theme=webp&kw=webp%20converter&m=e&d=c&c=76691136445782&ag=1227055160311186&msclkid=024126ffbd141fc2bb514100770aa72b&utm_source=bing&utm_medium=cpc&utm_campaign=EN-C1&utm_term=webp%20converter&utm_content=Pixillion%20-%20WebP%20Converter) | Desktop software for converting images between formats including WebP. |
| [Image Resizer Image Converter](https://imageresizer.com/image-converter) | Online tool for resizing and converting images to WebP format. |
| [Favicon Generator](https://favicon.io/favicon-converter/) | Tool for creating custom favicons and converting images into favicon files. |
| [Amazon S3](https://aws.amazon.com/s3/) | Object storage holding every uploaded image, private and versioned. |
| [Amazon CloudFront](https://aws.amazon.com/cloudfront/) | Content delivery network serving those images over HTTPS. |
| [ToWebP](https://towebp.io) | Free bulk images to WebP online converter |

---

### Deployment

---

#### Database Creation and Management

To create a PostgreSQL database, follow the steps provided by **Code Institute**:

1. Visit [PostgreSQL from Code Institute](https://dbs.ci-dbs.net/).
2. Complete the form to create a new database.
3. Once completed, you will receive the database URL via email.

##### Database Creation Steps

<details>
<summary>Click to view step one of database creation</summary>
            
![Click to view step one of database creation](assets/images/database-step-one.png)  
</details>

<details>
<summary>Click to view step two of database creation</summary>
            
![Click to view step two of database creation](assets/images/database-step-two.png)  
</details>

<details>
<summary>Click to view step three of database creation</summary>
            
![Click to view step three of database creation](assets/images/database-step-three.png)
</details>

##### Managing Your Database

You can manage the database you created with the [CI Database Maker](https://dbs.ci-dbs.net). This allows you to:

- View database connection details.
- Delete databases that are no longer required.  

<details>
<summary>Click to view the initial login page</summary>
            
![Click to view the initial login page](assets/images/db-management-login-page.png)
</details>

<details>
<summary>Click to view the management informational page</summary>
            
![Click to view the management informational page](assets/images/db-management-info-page.png)
</details>

#### Deploying Locally

To deploy the project locally, follow these steps:

##### 1. Clone / download the repository

You can copy the GitHub repository locally in one of two ways:

- **Option 1**: Download the ZIP file from the repository page and extract it to a folder on your computer.
- **Option 2**: Clone the repository using the following command:

```bash
git clone https://github.com/dvfrancis/the-cult-film-club.git
```
##### 2. Install dependencies

Open a terminal window, in the root project folder, and install all required packages:

```bash
pip3 install -r requirements.txt
```
##### 3. Setup environment variables

Check that `.gitignore` in the project root lists the following, so that sensitive data is never tracked by Git:

```bash
.env
.venv
__pycache__/
```

Then create a file named `.env` in the root directory. `settings.py` loads it with python-dotenv whenever it is present, so nothing has to be imported:

```bash
DEBUG=True
SECRET_KEY=add your secret key
DATABASE_URL=postgres://your_user@/the_cult_film_club
```

Leave `DEBUG=True` while developing. Production sets it to `False`, which is
also what switches on the HTTPS and secure-cookie settings, so the site is
unusable locally with it off.

`SECRET_KEY` and `DATABASE_URL` are the only two required. Stripe keys are
absent locally, so checkout does not work in development. Images do render,
because they come from CloudFront over public HTTPS and need no configuring.

###### The database URL must use a Unix socket

Note the empty host in the example above, between the `@` and the `/`. That is
not a typo, and the setup fails without it.

`settings.py` passes `ssl_require=True` to `dj_database_url`, which always sets
`sslmode=require` and overrides whatever the URL itself says. A local Postgres
installed through Homebrew runs with `ssl = off`, so it refuses the connection:

> server does not support SSL, but SSL was required

libpq ignores `sslmode` over a Unix domain socket, so leaving the host empty
avoids the problem entirely:

```bash
DATABASE_URL=postgres://your_user@/the_cult_film_club          # works
DATABASE_URL=postgres://your_user@localhost/the_cult_film_club # fails
```

The same clause rules out SQLite locally, because the `sslmode` option is
passed to whichever backend is configured.
##### 4. Migrate the database

Run the following commands to apply changes to the relevant database tables:

```bash
python3 manage.py makemigrations
python3 manage.py migrate
```

##### 5. Create the superuser account

Set up an admin account by running the command shown below, and following the prompts to complete superuser creation:

```bash
python3 manage.py createsuperuser
```

##### 6. Run the development server

Start the Django development server and then `Ctrl` + `Click` on Windows (or `Cmd` + `Click` on macOS) the URL displayed in the terminal, to open the site in your browser:

```bash
python3 manage.py runserver
```

##### 7. Access the admin panel

To access the Django Admin interface:

- Append `/admin` to the local URL in your browser.
- Log in using the superuser credentials you previously created.

You will now have full access to manage users, products, content, and more via the admin portal.

#### Deploying Remotely

The site is deployed to an Amazon EC2 instance, and deployment is automatic.
Merging a pull request into `main` is the whole process; there is no manual
step and no dashboard to click.

##### 1. What happens on merge

`.github/workflows/deploy.yml` runs. It exchanges a GitHub OIDC token for
temporary AWS credentials, then asks the instance to run its own deploy script
through an AWS Systems Manager document:

| Stage | What it does |
| --- | --- |
| Authenticate | OIDC token exchanged for short-lived credentials. No AWS keys are stored in GitHub |
| Invoke | The `DeployCultfilmclub` SSM document runs on the apps instance in `eu-west-2` |
| Deploy | The script pulls the commit, installs dependencies, collects static files, migrates and restarts the service |
| Verify | A smoke test requests the home page and expects HTTP 200 |
| Recover | If the smoke test fails, the code is rolled back to the previous commit and the service restarted |

Deploys are serialised by a concurrency group, so two quick merges cannot have
the instance pulling one commit while still installing another.

Documentation-only changes are skipped. A commit touching nothing but
`README.md`, `TESTING.md`, `CLAUDE.md` or `documentation/` does not deploy.

##### 2. Database safety

The script snapshots the database before running migrations, but only when
there is a migration to run. Migrations are deliberately never rolled back
automatically, because reversing one is more dangerous than leaving it in
place. The snapshot is the recovery path, and its name is printed in the
deploy log.

##### 3. Configuration on the server

Environment variables live in AWS Systems Manager Parameter Store and are
written to the instance before the service starts. Nothing sensitive is held
in the repository or in GitHub.

No AWS access keys exist anywhere. The instance reads its credentials from its
EC2 instance role, which is what lets it send email through Amazon SES and
write uploaded images to S3.

##### 4. Media and static files

Uploaded images go to a private S3 bucket and are served through CloudFront on
`media.cultfilmclub.dominicfrancis.co.uk`. The four CloudFormation templates
that build that are in `infra/`, and each one carries the command to apply it
in its header comment. They are applied by hand rather than by the deploy, so
that a change to infrastructure is always a deliberate act.

Static files are served by WhiteNoise from inside the application, using
`CompressedManifestStaticFilesStorage`. `staticfiles/` is committed, so
`collectstatic` must be re-run and the result committed whenever a static asset
changes.

##### 5. TLS

nginx on the instance terminates TLS with a Let's Encrypt certificate managed
by certbot, and proxies to the application over the loopback interface. It
answers plain HTTP with a redirect to HTTPS.

##### 6. Triggering a deploy by hand

The workflow also accepts a manual trigger, so a deploy can be run from the
Actions tab without pushing a commit. This is the way to redeploy after
changing a value in Parameter Store, since that alone does not produce a
commit.

Once deployed, the site is live at the address in the Site Link section above.
Append `/admin` to reach the Django admin panel using your superuser
credentials.

---

### Credits and References

---

- [Duckett, J. (2011) HTML & CSS Design and Build Websites](https://htmlandcssbook.com/) - Indianapolis: John Wiley & Sons, Inc.
- [Duckett, J. (2014) JavaScript and jQuery Interactive Front-End Web Development](https://javascriptbook.com/) - Indianapolis: John Wiley & Sons, Inc.
- [Django Tutorials by Corey Schafer](https://www.youtube.com/playlist?list=PL-osiE80TeTtoQCKZ03TU5fNfx2UY6U4p)
- [Codecademy Build Python Web Apps with Django](https://www.codecademy.com/enrolled/paths/build-python-web-apps-with-django).
- [Code Institute Boutique Ado project](https://learn.codeinstitute.net/courses/course-v1:CodeInstitute+BA101N+5/courseware/4201818c00aa4ba3a0dae243725f6e32/d3188bf68530497aa5fba55d07a9d7d7/).

---

### Acknowledgements

---

- [Andrew Parton](https://www.andrewparton.co.uk), for convincing me to finish this course.
- [Juliia Konovalova](https://github.com/IuliiaKonovalova), for her mentorship on every single one of these projects.

---

![GitHub last commit](https://img.shields.io/github/last-commit/dvfrancis/the-cult-film-club?style=for-the-badge&color=ca0000)
![GitHub commit activity](https://img.shields.io/github/commit-activity/m/dvfrancis/the-cult-film-club?style=for-the-badge&color=ff7900)
![GitHub issues](https://img.shields.io/github/issues/dvfrancis/the-cult-film-club?style=for-the-badge&color=ffb700)
![GitHub closed issues](https://img.shields.io/github/issues-closed/dvfrancis/the-cult-film-club?style=for-the-badge&color=080808)
![GitHub language count](https://img.shields.io/github/languages/count/dvfrancis/the-cult-film-club?style=for-the-badge&color=e1e1e3)
