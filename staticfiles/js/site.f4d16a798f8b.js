// The Cult Film Club: site chrome.
//
// - Header menus (Explore, Account): disclosure buttons with
//   [data-menu-toggle] and aria-controls pointing at the menu list.
// - Message toasts: [data-toast] elements dismiss after a delay, pause
//   while hovered or focused, and close from [data-toast-close]. Error
//   and warning toasts do not dismiss on a timer.
// - window.CultFilmClub.toast(level, text) adds a toast from script.
//   base.js uses it when a checkout request fails.
//
// The "plates registering" motion is pure CSS (home.css). A deferred
// script would start it after the first paint and make the type jump.

(function () {
  "use strict";

  var site = (window.CultFilmClub = window.CultFilmClub || {});

  // ---------- Header menus ----------

  var toggles = Array.prototype.slice.call(
    document.querySelectorAll("[data-menu-toggle]")
  );

  function menuFor(toggle) {
    return document.getElementById(toggle.getAttribute("aria-controls"));
  }

  function setMenu(toggle, open) {
    var menu = menuFor(toggle);
    if (!menu) {
      return;
    }
    toggle.setAttribute("aria-expanded", String(open));
    menu.hidden = !open;
  }

  function closeAll(except) {
    toggles.forEach(function (toggle) {
      if (toggle !== except) {
        setMenu(toggle, false);
      }
    });
  }

  toggles.forEach(function (toggle) {
    var menu = menuFor(toggle);
    if (!menu) {
      return;
    }
    var holder = toggle.parentElement;

    toggle.addEventListener("click", function () {
      var open = toggle.getAttribute("aria-expanded") === "true";
      closeAll(toggle);
      setMenu(toggle, !open);
    });

    // Down arrow opens the menu and moves into it
    toggle.addEventListener("keydown", function (event) {
      if (event.key === "ArrowDown") {
        event.preventDefault();
        closeAll(toggle);
        setMenu(toggle, true);
        var first = menu.querySelector("a");
        if (first) {
          first.focus();
        }
      }
    });

    // Arrow keys move between the links inside an open menu
    menu.addEventListener("keydown", function (event) {
      if (event.key !== "ArrowDown" && event.key !== "ArrowUp") {
        return;
      }
      var links = Array.prototype.slice.call(menu.querySelectorAll("a"));
      var index = links.indexOf(document.activeElement);
      if (index === -1) {
        return;
      }
      event.preventDefault();
      var step = event.key === "ArrowDown" ? 1 : -1;
      links[(index + step + links.length) % links.length].focus();
    });

    holder.addEventListener("focusout", function (event) {
      if (!event.relatedTarget || !holder.contains(event.relatedTarget)) {
        setMenu(toggle, false);
      }
    });
  });

  document.addEventListener("keydown", function (event) {
    if (event.key !== "Escape") {
      return;
    }
    toggles.forEach(function (toggle) {
      if (toggle.getAttribute("aria-expanded") === "true") {
        setMenu(toggle, false);
        toggle.focus();
      }
    });
  });

  document.addEventListener("click", function (event) {
    if (!event.target.closest(".nav__menu")) {
      closeAll(null);
    }
  });

  // ---------- Message toasts ----------

  var DELAY = 6000;
  var DELAY_LONG = 10000;

  function removeToast(toast) {
    if (toast.classList.contains("is-leaving")) {
      return;
    }
    var hadFocus = toast.contains(document.activeElement);
    toast.classList.add("is-leaving");
    window.setTimeout(function () {
      toast.remove();
      if (hadFocus) {
        var main = document.getElementById("main");
        if (main) {
          main.focus({ preventScroll: true });
        }
      }
    }, 260);
  }

  function armToast(toast) {
    var hasDetail = toast.querySelector(".toast__basket");
    var wait = hasDetail ? DELAY_LONG : DELAY;
    var timer = null;
    // Errors and warnings stay until the reader closes them, so a message
    // such as a failed payment never vanishes unread (WCAG 2.2.1).
    var stays =
      toast.classList.contains("toast--error") ||
      toast.classList.contains("toast--warning");

    function start() {
      if (stays) {
        return;
      }
      window.clearTimeout(timer);
      timer = window.setTimeout(function () {
        removeToast(toast);
      }, wait);
    }

    function pause() {
      window.clearTimeout(timer);
    }

    // Hover or keyboard focus holds the message until the reader leaves
    toast.addEventListener("mouseenter", pause);
    toast.addEventListener("mouseleave", start);
    toast.addEventListener("focusin", pause);
    toast.addEventListener("focusout", function (event) {
      if (!toast.contains(event.relatedTarget)) {
        start();
      }
    });

    var close = toast.querySelector("[data-toast-close]");
    if (close) {
      close.addEventListener("click", function () {
        removeToast(toast);
      });
    }

    start();
  }

  document.querySelectorAll("[data-toast]").forEach(armToast);

  document.addEventListener("keydown", function (event) {
    if (event.key !== "Escape") {
      return;
    }
    var active = document.activeElement;
    var toast = active && active.closest ? active.closest("[data-toast]") : null;
    if (toast) {
      removeToast(toast);
    }
  });

  var LABELS = {
    error: "Error",
    warning: "Warning",
    success: "Done",
    info: "Note"
  };

  site.toast = function (level, text) {
    var container = document.querySelector(".message-container");
    if (!container) {
      window.alert(text);
      return;
    }
    var name = LABELS[level] ? level : "info";

    var toast = document.createElement("div");
    toast.className = "toast toast--" + name;
    toast.setAttribute("data-toast", "");
    toast.setAttribute("role", name === "error" ? "alert" : "status");

    var label = document.createElement("p");
    label.className = "toast__level";
    label.textContent = LABELS[name];

    var body = document.createElement("p");
    body.className = "toast__text";
    body.textContent = text;

    var close = document.createElement("button");
    close.className = "toast__close";
    close.type = "button";
    close.setAttribute("data-toast-close", "");
    close.innerHTML =
      '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false">' +
      '<path d="M6 6l12 12M18 6 6 18"/></svg>' +
      '<span class="vh">Dismiss message</span>';

    toast.appendChild(label);
    toast.appendChild(body);
    toast.appendChild(close);
    container.appendChild(toast);
    armToast(toast);
  };
})();
