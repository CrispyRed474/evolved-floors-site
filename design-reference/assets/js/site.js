(function () {
  var page = document.body.getAttribute("data-page") || "";
  var events = [];
  var formStarted = false;
  var leadSent = false;
  var busy = false;

  function clean(params) {
    var out = {};
    Object.keys(params || {}).forEach(function (key) {
      if (params[key] !== undefined && params[key] !== "") out[key] = params[key];
    });
    return out;
  }

  function track(name, params) {
    var payload = clean(Object.assign({ event: name, page_type: page }, params));
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push(payload);
    events.push(payload);
    var panel = document.getElementById("event-log");
    if (panel) {
      panel.textContent = events.map(function (item) { return JSON.stringify(item); }).join("\n");
    }
  }

  document.addEventListener("click", function (event) {
    var node = event.target.closest("[data-track]");
    if (!node) return;
    track(node.getAttribute("data-track"), {
      location: node.getAttribute("data-location") || undefined,
      lead_type: node.getAttribute("data-lead-type") || undefined
    });
  });

  var menuBtn = document.getElementById("menu-btn");
  var panel = document.getElementById("nav-panel");
  function closeMenu() {
    if (!panel || !menuBtn) return;
    panel.classList.remove("is-open");
    menuBtn.setAttribute("aria-expanded", "false");
    document.body.classList.remove("menu-open");
  }
  function placeMenu() {
    var bar = document.querySelector(".header");
    if (!bar || !panel) return;
    panel.style.top = bar.getBoundingClientRect().bottom + "px";
  }
  function openMenu() {
    if (!panel || !menuBtn) return;
    placeMenu();
    panel.classList.add("is-open");
    menuBtn.setAttribute("aria-expanded", "true");
    var first = panel.querySelector("a");
    if (first) first.focus();
  }
  if (menuBtn && panel) {
    menuBtn.addEventListener("click", function () {
      if (panel.classList.contains("is-open")) closeMenu();
      else openMenu();
    });
    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape") closeMenu();
    });
    window.addEventListener("resize", function () {
      if (panel.classList.contains("is-open")) placeMenu();
    });
    panel.addEventListener("click", function (event) {
      if (event.target.closest("a")) closeMenu();
    });
  }

  function watchKeyboard() {
    var fields = document.querySelectorAll("input, select, textarea");
    fields.forEach(function (field) {
      field.addEventListener("focus", function () { document.body.classList.add("kb-open"); });
      field.addEventListener("blur", function () {
        window.setTimeout(function () {
          var active = document.activeElement;
          if (!active || !active.matches || !active.matches("input, select, textarea")) {
            document.body.classList.remove("kb-open");
          }
        }, 40);
      });
    });
  }
  watchKeyboard();

  var form = document.getElementById("tender-form");
  if (!form) return;

  var nswWords = /\b(byron|suffolk park|ballina|lennox|lismore|mullumbimby|bangalow|brunswick|ocean shores|tweed|kingscliff|pottsville|murwillumbah|alstonville|wollongbar|cabarita|casuarina|banora|fingal|bogangar|newrybar)\b/i;
  var allowed = { pdf: 1, jpg: 1, jpeg: 1, png: 1, webp: 1, dwg: 1, zip: 1 };
  var maxBytes = 20 * 1024 * 1024;
  var maxFiles = 3;

  function regionOf(value) {
    var match = String(value || "").match(/\b(\d{4})\b/);
    if (match) {
      var code = parseInt(match[1], 10);
      if (code >= 2477 && code <= 2490) return "northern_nsw";
      if (code >= 4207 && code <= 4230) return "gold_coast";
      if ((code >= 4000 && code <= 4206) || (code >= 4300 && code <= 4310) || (code >= 4500 && code <= 4521)) return "brisbane";
      return "review";
    }
    if (nswWords.test(value || "")) return "northern_nsw";
    return "unspecified";
  }

  function validPhone(value) {
    var digits = String(value || "").replace(/[\s()\-]/g, "");
    if (!digits) return true;
    return /^04\d{8}$/.test(digits) ||
      /^0[2378]\d{8}$/.test(digits) ||
      /^1[38]00\d{6}$/.test(digits) ||
      /^\+614\d{8}$/.test(digits) ||
      /^\+61[2378]\d{8}$/.test(digits) ||
      /^\+611[38]00\d{6}$/.test(digits);
  }

  function validEmail(value) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(String(value || "").trim());
  }

  function setError(id, message) {
    var field = document.getElementById(id);
    var wrap = field ? field.closest(".field") : null;
    var slot = document.getElementById(id + "-error");
    if (wrap) wrap.setAttribute("data-invalid", message ? "true" : "false");
    if (field) field.setAttribute("aria-invalid", message ? "true" : "false");
    if (slot) {
      slot.hidden = !message;
      slot.textContent = message || "";
    }
  }

  function clearErrors() {
    ["name", "email", "site", "project", "phone", "plans", "portal"].forEach(function (id) {
      setError(id, "");
    });
    var summary = document.getElementById("form-error");
    if (summary) { summary.hidden = true; summary.textContent = ""; }
  }

  var site = document.getElementById("site");
  var supply = document.getElementById("supply-note");
  function refreshSupply() {
    if (!site || !supply) return;
    var region = regionOf(site.value);
    if (region === "northern_nsw") {
      supply.hidden = false;
      supply.textContent = "Northern NSW is supply only, including Byron Bay. We can price materials for delivery. We do not install, measure on site, or book a studio there. Your other answers stay on this form.";
    } else {
      supply.hidden = false;
      supply.textContent = "Supply and installation is offered on the Gold Coast and in Brisbane. Any other postcode is checked by the team before pricing. Northern NSW, postcodes 2477 to 2490, is supply only.";
    }
  }
  if (site) site.addEventListener("input", refreshSupply);
  refreshSupply();

  form.addEventListener("focusin", function () {
    if (formStarted) return;
    formStarted = true;
    track("form_start", { form_variant: "short_v1" });
  });

  var more = document.getElementById("more-fields");
  var moreBtn = document.getElementById("more-btn");
  if (moreBtn && more) {
    moreBtn.addEventListener("click", function () {
      var open = more.hasAttribute("hidden");
      if (open) more.removeAttribute("hidden");
      else more.setAttribute("hidden", "");
      moreBtn.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  function fileProblems(input) {
    var files = input && input.files ? Array.prototype.slice.call(input.files) : [];
    if (!files.length) return "";
    if (files.length > maxFiles) return "Attach up to 3 files, or send a link instead.";
    for (var i = 0; i < files.length; i += 1) {
      var name = files[i].name || "";
      var ext = name.split(".").pop().toLowerCase();
      if (!allowed[ext]) return "Use PDF, JPG, PNG, WEBP, DWG or ZIP.";
      if (files[i].size > maxBytes) return "Each file needs to be 20 MB or smaller. Send a link if the set is larger.";
    }
    return "";
  }

  form.addEventListener("submit", function (event) {
    event.preventDefault();
    if (busy || leadSent) return;
    clearErrors();
    var first = null;
    function fail(id, message) {
      setError(id, message);
      if (!first) first = document.getElementById(id);
    }

    var name = document.getElementById("name").value.trim();
    var email = document.getElementById("email").value.trim();
    var place = site.value.trim();
    var project = document.getElementById("project").value;
    var phone = document.getElementById("phone").value.trim();
    var plans = document.getElementById("plans");
    var portal = document.getElementById("portal").value.trim();

    if (!name) fail("name", "Enter your name.");
    if (!email) fail("email", "Enter an email address.");
    else if (!validEmail(email)) fail("email", "Enter an email address like name@company.com.au.");
    if (!place) fail("site", "Enter the site suburb or a 4 digit postcode.");
    if (!project) fail("project", "Choose a project type.");
    if (phone && !validPhone(phone)) fail("phone", "Use an Australian number, such as 0412 345 678 or 07 5500 0000.");
    var fileError = fileProblems(plans);
    if (fileError) fail("plans", fileError);
    if (portal && !/^https?:\/\/\S+$/i.test(portal)) fail("portal", "Paste a full link, starting with https://, or leave this blank.");

    if (first) {
      var summary = document.getElementById("form-error");
      summary.hidden = false;
      summary.textContent = "Some details need a correction. Nothing has been sent.";
      first.focus();
      return;
    }

    var uploadFail = document.getElementById("sim-upload").checked;
    var networkFail = document.getElementById("sim-network").checked;
    var slow = document.getElementById("sim-slow").checked;
    var hasFiles = plans.files && plans.files.length > 0;
    var region = regionOf(place);

    busy = true;
    var button = document.getElementById("send-btn");
    button.disabled = true;
    button.setAttribute("aria-busy", "true");
    button.textContent = slow || networkFail ? "Sending..." : "Sending...";
    var status = document.getElementById("form-status");
    status.hidden = true;

    window.setTimeout(function () {
      busy = false;
      button.disabled = false;
      button.setAttribute("aria-busy", "false");
      button.textContent = "Send tender";

      if (uploadFail && !hasFiles) {
        setError("plans", "To test an upload failure, attach a file first. Your other answers are still here.");
        document.getElementById("plans").focus();
        return;
      }

      if (networkFail || (uploadFail && hasFiles)) {
        var reason = networkFail ? "simulated_network" : "simulated_upload_failure";
        if (hasFiles || networkFail) {
          track("upload_error", { reason: reason, form_variant: "short_v1", region: region });
        }
        status.hidden = false;
        status.textContent = networkFail
          ? "The connection did not finish. Nothing was accepted, and any files stayed on this page. Email the plans to showroom@elfloors.com.au or call 1300 45 11 32."
          : "The file did not go through. Your answers are still here. Try again, paste a tender link, or email the plans to showroom@elfloors.com.au.";
        status.focus();
        return;
      }

      if (hasFiles) track("upload_success", { file_count: plans.files.length, form_variant: "short_v1", region: region });
      if (!leadSent) {
        leadSent = true;
        track("generate_lead", { lead_type: "commercial", region: region, form_variant: "short_v1" });
      }
      status.hidden = false;
      var supplyLine = region === "northern_nsw"
        ? " Northern NSW is recorded as supply only. No installation has been booked."
        : " No installation has been booked. Dates and capacity are confirmed separately.";
      status.textContent = "Simulated acceptance only. Nothing was stored or sent to the team." + supplyLine;
      status.focus();
      button.disabled = true;
    }, slow || networkFail ? 2500 : 350);
  });
})();
