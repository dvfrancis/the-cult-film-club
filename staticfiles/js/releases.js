// The Cult Film Club: catalogue, release detail and staff release pages.
//
// - Sort: #sort-select carries data-sort and data-direction on each
//   option. A change copies them into the hidden #sort-field and
//   #direction-field of #filter-form and submits it. The releases view
//   reads "sort" and "direction"; an empty pair falls back to title order.
//   base.js owns the four filter selects and the reset button.
// - Gallery: [data-gallery-src] thumbnails swap #sheet-main-image. Without
//   this script each thumbnail is a plain link to the full image.
// - Confirm: a form with data-confirm asks before it submits. This
//   replaces the inline onsubmit and onclick handlers.

(function () {
  "use strict";

  // ---------- Sort ----------

  var sortSelect = document.getElementById("sort-select");
  var filterForm = document.getElementById("filter-form");

  if (sortSelect && filterForm) {
    sortSelect.addEventListener("change", function () {
      var option = sortSelect.options[sortSelect.selectedIndex];
      var sortField = document.getElementById("sort-field");
      var directionField = document.getElementById("direction-field");
      var sort = option.getAttribute("data-sort") || "";
      var direction = option.getAttribute("data-direction") || "";

      // An empty field is disabled so it leaves the query string
      sortField.value = sort;
      sortField.disabled = !sort;
      directionField.value = direction;
      directionField.disabled = !direction;
      filterForm.submit();
    });
  }

  // ---------- Gallery ----------

  var mainImage = document.getElementById("sheet-main-image");
  var thumbs = Array.prototype.slice.call(
    document.querySelectorAll("[data-gallery-src]")
  );

  if (mainImage && thumbs.length) {
    thumbs.forEach(function (thumb) {
      thumb.addEventListener("click", function (event) {
        event.preventDefault();
        // A srcset wins over src, so the old one has to go or be replaced
        // before the swap shows (issue #150). Images without WebP copies
        // carry no data-gallery-srcset and fall back to src alone.
        var srcset = thumb.getAttribute("data-gallery-srcset");
        if (srcset) {
          mainImage.sizes = thumb.getAttribute("data-gallery-sizes");
          mainImage.srcset = srcset;
        } else {
          mainImage.removeAttribute("srcset");
          mainImage.removeAttribute("sizes");
        }
        mainImage.src = thumb.getAttribute("data-gallery-src");
        mainImage.alt = thumb.getAttribute("data-gallery-alt");
        thumbs.forEach(function (other) {
          other.removeAttribute("aria-current");
        });
        thumb.setAttribute("aria-current", "true");
      });
    });
  }

  // ---------- Confirm before a destructive submit ----------

  document.querySelectorAll("form[data-confirm]").forEach(function (form) {
    form.addEventListener("submit", function (event) {
      if (!window.confirm(form.getAttribute("data-confirm"))) {
        event.preventDefault();
      }
    });
  });
})();
