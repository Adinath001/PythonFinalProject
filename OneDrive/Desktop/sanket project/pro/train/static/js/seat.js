document.addEventListener("DOMContentLoaded", function () {
  const seatMap = document.getElementById("seat-map");
  const selectedList = document.getElementById("selected-seats");
  const bookBtn = document.getElementById("book-btn");
  const totalPriceEl = document.getElementById("total-price");
  let selected = [];
  let seatPrices = {}; // Store price for each seat
  let coachStates = {}; // track which coaches are expanded

  function fetchLayout() {
    fetch(`/api/train/${TRAIN_ID}/seats/`)
      .then((r) => r.json())
      .then((data) => renderLayout(data));
  }

  function renderLayout(data) {
    seatMap.innerHTML = "";
    data.coaches.forEach((coach) => {
      const coachKey = `coach_${coach.coach_number}`;
      if (!(coachKey in coachStates)) {
        coachStates[coachKey] = true; // expand by default
      }

      const coachContainer = document.createElement("div");
      coachContainer.className = "coach-container mb-4";

      // Coach Header
      const header = document.createElement("div");
      header.className = "coach-header";
      header.innerHTML = `
        <div class="coach-title-section">
          <i class="fas fa-train coach-icon"></i>
          <div class="coach-info">
            <h5 class="coach-name">Coach ${coach.coach_number}</h5>
            <span class="coach-class-badge">${coach.class_type}</span>
          </div>
          <div class="coach-seat-count">${
            coach.seats ? coach.seats.length : 0
          } Seats</div>
        </div>
        <div class="coach-toggle">
          <i class="fas fa-chevron-down"></i>
        </div>
      `;
      header.addEventListener("click", (e) => {
        // Prevent event bubbling
        e.stopPropagation();
        // Toggle the state
        coachStates[coachKey] = !coachStates[coachKey];
        toggleCoachContent(coachKey, coachStates[coachKey]);
      });
      coachContainer.appendChild(header);

      // Coach Content (seat layout)
      const contentDiv = document.createElement("div");
      contentDiv.className = "coach-content";
      contentDiv.id = coachKey;

      if (!coach.seats || coach.seats.length === 0) {
        const note = document.createElement("div");
        note.className = "no-seats-message";
        note.innerHTML =
          '<i class="fas fa-info-circle"></i> No seats available for this coach.';
        contentDiv.appendChild(note);
      } else {
        // Build modern IRCTC-style layout with grid
        const seatGrid = document.createElement("div");
        seatGrid.className = "irctc-seat-grid";

        // Group seats by row number
        const seatsByRow = {};
        coach.seats.forEach((s) => {
          const row = s.row_number || 1;
          if (!seatsByRow[row]) seatsByRow[row] = [];
          seatsByRow[row].push(s);
        });

        // Render rows with aisle in modern grid
        Object.keys(seatsByRow)
          .sort((a, b) => parseInt(a) - parseInt(b))
          .forEach((row) => {
            const rowDiv = document.createElement("div");
            rowDiv.className = "seat-row";

            const seats = seatsByRow[row].sort((a, b) => {
              return a.seat_number.localeCompare(b.seat_number);
            });

            // For modern layout: split into left (2 seats), center aisle, right (2 seats)
            const mid = Math.ceil(seats.length / 2);
            const leftSeats = seats.slice(0, mid);
            const rightSeats = seats.slice(mid);

            // Row number label
            const rowLabel = document.createElement("div");
            rowLabel.className = "aisle";
            rowLabel.innerHTML = `<span>${row}</span>`;
            rowDiv.appendChild(rowLabel);

            // Left side seats
            const leftDiv = document.createElement("div");
            leftDiv.className = "seat-side left-side";
            leftSeats.forEach((s) => {
              const seatEl = createSeatElement(s);
              seatEl.addEventListener("click", (e) => {
                e.stopPropagation();
                toggleSelect(s.id, seatEl);
              });
              leftDiv.appendChild(seatEl);
            });
            rowDiv.appendChild(leftDiv);

            // Center aisle divider
            const aisle = document.createElement("div");
            aisle.className = "aisle";
            aisle.style.margin = "0 0.5rem";
            rowDiv.appendChild(aisle);

            // Right side seats
            const rightDiv = document.createElement("div");
            rightDiv.className = "seat-side right-side";
            rightSeats.forEach((s) => {
              const seatEl = createSeatElement(s);
              seatEl.addEventListener("click", (e) => {
                e.stopPropagation();
                toggleSelect(s.id, seatEl);
              });
              rightDiv.appendChild(seatEl);
            });
            rowDiv.appendChild(rightDiv);

            // Right row number label
            const rowLabelRight = document.createElement("div");
            rowLabelRight.className = "aisle";
            rowLabelRight.innerHTML = `<span>${row}</span>`;
            rowDiv.appendChild(rowLabelRight);

            seatGrid.appendChild(rowDiv);
          });

        contentDiv.appendChild(seatGrid);
      }

      // Set initial visibility state
      contentDiv.classList.toggle("hidden", !coachStates[coachKey]);
      coachContainer.appendChild(contentDiv);
      seatMap.appendChild(coachContainer);
    });
  }

  function toggleCoachContent(coachKey, show) {
    const content = document.getElementById(coachKey);
    const header = content ? content.previousElementSibling : null;
    const toggleIcon = header ? header.querySelector(".coach-toggle i") : null;

    if (content) {
      if (show) {
        // Show the content
        content.classList.remove("hidden");
        content.classList.add("show");
        if (toggleIcon) {
          toggleIcon.classList.remove("fa-chevron-down");
          toggleIcon.classList.add("fa-chevron-up");
        }
      } else {
        // Hide the content
        content.classList.remove("show");
        content.classList.add("hidden");
        if (toggleIcon) {
          toggleIcon.classList.remove("fa-chevron-up");
          toggleIcon.classList.add("fa-chevron-down");
        }
      }
    }
  }

  function createSeatElement(seat) {
    const seatEl = document.createElement("div");
    seatEl.className = "irctc-seat " + seatClass(seat.status);
    seatEl.dataset.id = seat.id;
    seatEl.dataset.seatNumber = seat.seat_number;
    seatEl.dataset.price = seat.price || 0; // Store price in data attribute

    if (seat.status === "B" || seat.status === "L") {
      seatEl.style.cursor = "not-allowed";
    }

    // Seat with tooltip
    const seatInner = document.createElement("div");
    seatInner.className = "seat-inner";
    seatInner.textContent = seat.seat_number;
    seatEl.appendChild(seatInner);

    const tooltip = document.createElement("div");
    tooltip.className = "seat-tooltip";
    tooltip.textContent = `${seat.seat_number} - ${getStatusText(seat.status)}`;
    seatEl.appendChild(tooltip);

    return seatEl;
  }

  function getStatusText(status) {
    const statusMap = {
      A: "Available",
      S: "Selected",
      B: "Booked",
      L: "Locked",
    };
    return statusMap[status] || "Unknown";
  }

  function toggleCoachContent(coachKey, show) {
    const contentDiv = document.getElementById(coachKey);
    const coachContainer = contentDiv ? contentDiv.parentElement : null;
    const header = coachContainer
      ? coachContainer.querySelector(".coach-header")
      : null;
    const toggleIcon = header ? header.querySelector(".coach-toggle i") : null;

    if (!contentDiv || !header) return;

    if (show) {
      // Show the content
      contentDiv.classList.remove("hidden");
      contentDiv.classList.add("show");
      if (toggleIcon) {
        toggleIcon.classList.remove("fa-chevron-down");
        toggleIcon.classList.add("fa-chevron-up");
      }
    } else {
      // Hide the content
      contentDiv.classList.remove("show");
      contentDiv.classList.add("hidden");
      if (toggleIcon) {
        toggleIcon.classList.remove("fa-chevron-up");
        toggleIcon.classList.add("fa-chevron-down");
      }
    }
  }

  function seatClass(status) {
    if (status == "A") return "available";
    if (status == "S") return "selected";
    if (status == "B") return "booked";
    if (status == "L") return "locked";
    return "";
  }

  function toggleSelect(seatId, el) {
    // Prevent selecting booked/locked seats
    if (el.classList.contains("booked") || el.classList.contains("locked")) {
      showNotification("This seat is not available!", "error");
      return;
    }
    if (selected.includes(seatId)) {
      // unlock
      fetch("/api/seat/lock/", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "X-CSRFToken": getCookie("csrftoken"),
        },
        body: JSON.stringify({ seat_id: seatId, action: "unlock" }),
      })
        .then((r) => r.json())
        .then((resp) => {
          if (resp.ok) {
            selected = selected.filter((x) => x !== seatId);
            updateSelected();
            el.classList.remove("selected");
            el.classList.add("available");
            showNotification("Seat deselected!", "info");
          }
        });
    } else {
      // lock
      fetch("/api/seat/lock/", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "X-CSRFToken": getCookie("csrftoken"),
        },
        body: JSON.stringify({ seat_id: seatId, action: "lock" }),
      })
        .then((r) => r.json())
        .then((resp) => {
          if (resp.ok) {
            selected.push(seatId);
            updateSelected();
            el.classList.remove("available");
            el.classList.add("selected");
            showNotification(
              `Seat ${el.dataset.seatNumber} selected!`,
              "success"
            );
          } else {
            showNotification(resp.message || "Cannot lock seat", "error");
          }
        });
    }
  }

  function updateSelected() {
    selectedList.innerHTML = "";
    let totalPrice = 0;

    if (selected.length === 0) {
      selectedList.innerHTML =
        '<li class="no-seats-selected">No seats selected yet</li>';
      if (totalPriceEl) {
        totalPriceEl.textContent = "₹0";
      }
      return;
    }

    selected.forEach((id) => {
      const seatEl = document.querySelector(`[data-id="${id}"]`);
      const seatNum = seatEl ? seatEl.dataset.seatNumber : `ID: ${id}`;
      const price = seatEl ? parseFloat(seatEl.dataset.price) || 0 : 0;
      totalPrice += price;

      const li = document.createElement("li");
      li.className = "selected-seat-item";
      li.innerHTML = `<span class="seat-badge">${seatNum}</span>`;
      selectedList.appendChild(li);
    });

    // Update total price display
    if (totalPriceEl) {
      totalPriceEl.textContent = "₹" + totalPrice.toLocaleString("en-IN");
    }
  }

  function showNotification(message, type) {
    const notification = document.createElement("div");
    notification.className = `notification notification-${type}`;
    notification.innerHTML = `<i class="fas fa-${
      type === "success"
        ? "check-circle"
        : type === "error"
        ? "exclamation-circle"
        : "info-circle"
    }"></i> ${message}`;
    document.body.appendChild(notification);

    setTimeout(() => {
      notification.classList.add("show");
    }, 10);

    setTimeout(() => {
      notification.classList.remove("show");
      setTimeout(() => notification.remove(), 300);
    }, 3000);
  }

  // When the modal is shown, populate passenger rows and form fields (no AJAX submit)
  const passengerRows = document.getElementById("passenger-rows");
  const seatHiddenInputs = document.getElementById("seat-hidden-inputs");

  document
    .getElementById("passengerModal")
    .addEventListener("show.bs.modal", () => {
      // If user is not authenticated redirect to login first
      if (typeof IS_AUTH !== "undefined" && !IS_AUTH) {
        window.location.href = LOGIN_URL;
        return;
      }

      if (selected.length === 0) {
        alert("Select seats first");
        // hide the modal if no seats
        const modalEl = document.getElementById("passengerModal");
        const modal =
          bootstrap.Modal.getInstance(modalEl) || new bootstrap.Modal(modalEl);
        modal.hide();
        return;
      }
      passengerRows.innerHTML = "";
      seatHiddenInputs.innerHTML = "";
      // populate hidden inputs for seats
      selected.forEach((seatId) => {
        const inp = document.createElement("input");
        inp.type = "hidden";
        inp.name = "seats";
        inp.value = seatId;
        seatHiddenInputs.appendChild(inp);
      });

      // set travel date by default to today
      const travelInput = document.getElementById("travel_date_input");
      if (travelInput) {
        travelInput.value = new Date().toISOString().split("T")[0];
      }

      selected.forEach((seatId, idx) => {
        const row = document.createElement("div");
        row.className = "row g-2 mb-2";
        row.innerHTML = `
        <div class="col-md-4">
          <label class="form-label">Name</label>
          <input name="passenger_name_${idx}" class="form-control passenger-name" data-seat="${seatId}" value="Passenger ${
          idx + 1
        }" />
        </div>
        <div class="col-md-3">
          <label class="form-label">Age</label>
          <input name="passenger_age_${idx}" type="number" class="form-control passenger-age" value="30" />
        </div>
        <div class="col-md-3">
          <label class="form-label">Gender</label>
          <select name="passenger_gender_${idx}" class="form-select passenger-gender">
            <option value="M">Male</option>
            <option value="F">Female</option>
            <option value="O">Other</option>
          </select>
        </div>
        <div class="col-md-2 d-flex align-items-end">
          <small class="text-muted">Seat ID: ${seatId}</small>
        </div>
      `;
        passengerRows.appendChild(row);
      });
    });
  // No AJAX booking submit: the form will POST normally to server which will redirect or return PDF

  function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== "") {
      const cookies = document.cookie.split(";");
      for (let i = 0; i < cookies.length; i++) {
        const cookie = cookies[i].trim();
        if (cookie.substring(0, name.length + 1) === name + "=") {
          cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
          break;
        }
      }
    }
    return cookieValue;
  }

  fetchLayout();
  setInterval(fetchLayout, 10000); // poll every 10s to update locks/bookings
});
