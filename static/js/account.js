// Account and sign-in pages (account.html and templates/allauth/).
//
// - [data-confirm] on a form or a submit button asks before the form
//   submits. The attribute holds the question. A cancelled dialog stops
//   the submit, so nothing is deleted.
// - select[data-autosubmit] submits its GET form on change. The form's
//   [data-autosubmit-fallback] button stays for visitors without JS and
//   is hidden here.
// - a[data-history-back] goes back one page when there is a page to go
//   back to. Its href is the fallback.

(function () {
  "use strict";

  document.addEventListener("submit", function (event) {
    var form = event.target;
    var submitter = event.submitter;
    var question =
      (submitter && submitter.getAttribute("data-confirm")) ||
      form.getAttribute("data-confirm");
    if (question && !window.confirm(question)) {
      event.preventDefault();
    }
  });

  document.querySelectorAll("select[data-autosubmit]").forEach(function (select) {
    var form = select.form;
    if (!form) {
      return;
    }
    var fallback = form.querySelector("[data-autosubmit-fallback]");
    if (fallback) {
      fallback.hidden = true;
    }
    select.addEventListener("change", function () {
      form.submit();
    });
  });

  document.querySelectorAll("a[data-history-back]").forEach(function (link) {
    link.addEventListener("click", function (event) {
      if (window.history.length > 1 && document.referrer) {
        event.preventDefault();
        window.history.back();
      }
    });
  });
})();
