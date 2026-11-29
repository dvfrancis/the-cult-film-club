// The Cult Film Club: cookie consent and Google Analytics.
//
// Contract (the privacy policy describes exactly this):
// - The choice lives in a first-party cookie "cfc_consent", value
//   "granted" or "denied", max-age 180 days, path=/, SameSite=Lax, and
//   Secure when the page is served over https.
// - The banner shows while the cookie is absent. The footer's
//   [data-cookie-open] button reopens it at any time.
// - Google Analytics loads only when the choice is "granted". Before
//   that, no request goes to Google and no _ga cookie is set.
// - A "denied" choice deletes any _ga and _ga_* cookies on this host and
//   its parent domains, and disables a tag already loaded on this page.
//
// The measurement id comes from a json_script element with the id
// "ga-measurement-id". With no id, nothing loads whatever the choice.

(function () {
  "use strict";

  var COOKIE = "cfc_consent";
  var MAX_AGE = 180 * 24 * 60 * 60;

  var banner = document.getElementById("consent");
  if (!banner) {
    return;
  }
  var title = document.getElementById("consent-title");
  var settings = document.getElementById("consent-settings");
  var analyticsBox = document.getElementById("consent-analytics");
  var settingsBtn = banner.querySelector('[data-consent="settings"]');
  var saveBtn = banner.querySelector('[data-consent="save"]');
  var opener = null;
  var loaded = false;

  function measurementId() {
    var node = document.getElementById("ga-measurement-id");
    if (!node) {
      return "";
    }
    try {
      return String(JSON.parse(node.textContent) || "");
    } catch (error) {
      return "";
    }
  }

  function readChoice() {
    var parts = document.cookie ? document.cookie.split(";") : [];
    for (var i = 0; i < parts.length; i++) {
      var pair = parts[i].trim();
      if (pair.indexOf(COOKIE + "=") === 0) {
        var value = pair.substring(COOKIE.length + 1);
        return value === "granted" || value === "denied" ? value : null;
      }
    }
    return null;
  }

  function storeChoice(value) {
    var cookie =
      COOKIE + "=" + value +
      "; Max-Age=" + MAX_AGE +
      "; Path=/; SameSite=Lax";
    if (window.location.protocol === "https:") {
      cookie += "; Secure";
    }
    document.cookie = cookie;
  }

  // Every domain a _ga cookie could have been set on: no domain (host
  // only), the host itself, and each parent domain. The browser ignores
  // a public suffix such as .co.uk, so trying it does no harm.
  function cookieDomains() {
    var labels = window.location.hostname.split(".");
    var domains = [""];
    for (var i = 0; i < labels.length - 1; i++) {
      var domain = labels.slice(i).join(".");
      domains.push(domain, "." + domain);
    }
    return domains;
  }

  function deleteAnalyticsCookies() {
    var parts = document.cookie ? document.cookie.split(";") : [];
    var domains = cookieDomains();
    parts.forEach(function (part) {
      var name = part.split("=")[0].trim();
      if (name !== "_ga" && name.indexOf("_ga_") !== 0) {
        return;
      }
      domains.forEach(function (domain) {
        document.cookie =
          name + "=; Max-Age=0; Path=/" +
          (domain ? "; Domain=" + domain : "");
      });
    });
  }

  function loadAnalytics() {
    var id = measurementId();
    if (!id || loaded) {
      if (id) {
        window["ga-disable-" + id] = false;
      }
      return;
    }
    loaded = true;
    window["ga-disable-" + id] = false;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () {
      window.dataLayer.push(arguments);
    };
    window.gtag("js", new Date());
    window.gtag("config", id);

    var script = document.createElement("script");
    script.async = true;
    script.src =
      "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(id);
    document.head.appendChild(script);
  }

  function stopAnalytics() {
    var id = measurementId();
    if (id && loaded) {
      // A tag already running on this page stops sending
      window["ga-disable-" + id] = true;
    }
    deleteAnalyticsCookies();
  }

  function apply(choice) {
    if (choice === "granted") {
      loadAnalytics();
    } else {
      stopAnalytics();
    }
  }

  function showSettings(show) {
    settings.hidden = !show;
    saveBtn.hidden = !show;
    settingsBtn.setAttribute("aria-expanded", String(show));
  }

  function close(choice) {
    storeChoice(choice);
    apply(choice);
    banner.hidden = true;
    showSettings(false);
    // Hand focus back to where the reader was, or to the page itself
    var target = opener || document.getElementById("main");
    opener = null;
    if (target) {
      target.focus({ preventScroll: true });
    }
  }

  function open(from) {
    opener = from || null;
    analyticsBox.checked = readChoice() === "granted";
    banner.hidden = false;
    if (from) {
      showSettings(true);
      analyticsBox.focus();
    } else if (title) {
      title.focus({ preventScroll: true });
    }
  }

  banner.addEventListener("click", function (event) {
    var button = event.target.closest("[data-consent]");
    if (!button) {
      return;
    }
    var action = button.getAttribute("data-consent");

    if (action === "accept") {
      close("granted");
    } else if (action === "reject") {
      close("denied");
    } else if (action === "settings") {
      var show = settings.hidden;
      showSettings(show);
      if (show) {
        analyticsBox.focus();
      }
    } else if (action === "save") {
      close(analyticsBox.checked ? "granted" : "denied");
    }
  });

  document.querySelectorAll("[data-cookie-open]").forEach(function (button) {
    button.addEventListener("click", function () {
      open(button);
    });
  });

  var stored = readChoice();
  if (stored) {
    apply(stored);
  } else {
    // No choice yet: analytics stay off and the banner asks
    banner.hidden = false;
  }
})();
