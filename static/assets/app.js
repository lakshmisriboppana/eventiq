document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("predictionForm");
    if (!form) return;

    const submitBtn = document.getElementById("submitBtn");
    const ticketTypeField = document.getElementById("ticket_type");
    const ticketPriceField = document.getElementById("ticket_price");

    const messageBox = document.getElementById("messageBox");
    const resultsSection = document.getElementById("resultsSection");

    const predictedLow = document.getElementById("predictedLow");
    const predictedExpected = document.getElementById("predictedExpected");
    const predictedHigh = document.getElementById("predictedHigh");
    const confidenceLevel = document.getElementById("confidenceLevel");
    const venueList = document.getElementById("venueList");

    function showMessage(message, type = "success") {
        if (!messageBox) return;
        messageBox.textContent = message;
        messageBox.className = `message ${type}`;
        messageBox.classList.remove("hidden");
    }

    function hideMessage() {
        if (!messageBox) return;
        messageBox.textContent = "";
        messageBox.className = "message hidden";
    }

    function formatCurrency(value) {
        const amount = Number(value || 0);
        return `₹${amount.toLocaleString("en-IN")}`;
    }

    function toTitleCase(value) {
        if (!value) return "-";
        return String(value)
            .replace(/_/g, " ")
            .replace(/\b\w/g, char => char.toUpperCase());
    }

    function updateTicketPriceState() {
        if (!ticketTypeField || !ticketPriceField) return;

        const ticketType = ticketTypeField.value.trim().toLowerCase();

        if (ticketType === "free") {
            ticketPriceField.value = "0";
            ticketPriceField.setAttribute("readonly", "readonly");
        } else {
            ticketPriceField.removeAttribute("readonly");
        }
    }

    function renderPrediction(prediction) {
        if (predictedLow) {
            predictedLow.textContent = prediction.predicted_low ?? 0;
        }
        if (predictedExpected) {
            predictedExpected.textContent = prediction.predicted_expected ?? 0;
        }
        if (predictedHigh) {
            predictedHigh.textContent = prediction.predicted_high ?? 0;
        }
        if (confidenceLevel) {
            confidenceLevel.textContent = toTitleCase(prediction.confidence ?? "-");
        }
    }

    function renderVenues(venues) {
        if (!venueList) return;

        venueList.innerHTML = "";

        if (!venues || venues.length === 0) {
            venueList.innerHTML = `
                <div class="empty-state">
                    No matching venues found for this event.
                </div>
            `;
            return;
        }

        venues.forEach((venue) => {
            const reasons = Array.isArray(venue.reasons) ? venue.reasons : [];
            const risks = Array.isArray(venue.risks) ? venue.risks : [];

            const reasonTags = reasons.length
                ? reasons.map(reason => `<span class="tag reason">${reason}</span>`).join("")
                : `<span class="tag reason">No major advantages listed</span>`;

            const riskTags = risks.length
                ? risks.map(risk => `<span class="tag risk">${risk}</span>`).join("")
                : `<span class="tag neutral">No major risks found</span>`;

            const card = document.createElement("div");
            card.className = "venue-card";

            card.innerHTML = `
                <div class="venue-card-header">
                    <div>
                        <h3>${venue.name || "Unnamed Venue"}</h3>
                        <div class="venue-location">
                            ${venue.locality || "Unknown Area"}, ${venue.city || "Unknown City"}
                        </div>
                    </div>
                    <div class="score-badge">Score: ${venue.score ?? 0}</div>
                </div>

                <div class="venue-meta">
                    <div><strong>Capacity:</strong> ${venue.capacity_min ?? 0} - ${venue.capacity_max ?? 0}</div>
                    <div><strong>Cost:</strong> ${formatCurrency(venue.base_cost)}</div>
                    <div><strong>Format:</strong> ${toTitleCase(venue.indoor_outdoor)}</div>
                </div>

                <div class="tag-section">
                    <h4>Why it fits</h4>
                    <div class="tag-list">${reasonTags}</div>
                </div>

                <div class="tag-section">
                    <h4>Possible risks</h4>
                    <div class="tag-list">${riskTags}</div>
                </div>
            `;

            venueList.appendChild(card);
        });
    }

    form.addEventListener("submit", async (event) => {
        event.preventDefault();
        hideMessage();

        if (resultsSection) {
            resultsSection.classList.add("hidden");
        }

        if (venueList) {
            venueList.innerHTML = "";
        }

        const payload = {
            event_type: document.getElementById("event_type").value.trim(),
            visibility: document.getElementById("visibility").value.trim(),
            expected_invitees: Number(document.getElementById("expected_invitees").value || 0),
            city: document.getElementById("city").value.trim(),
            preferred_area: document.getElementById("preferred_area").value.trim(),
            event_datetime: document.getElementById("event_datetime").value,
            indoor_outdoor: document.getElementById("indoor_outdoor").value.trim(),
            ticket_type: document.getElementById("ticket_type").value.trim(),
            ticket_price: Number(document.getElementById("ticket_price").value || 0),
            budget_max: Number(document.getElementById("budget_max").value || 0)
        };

        submitBtn.disabled = true;
        submitBtn.textContent = "Predicting...";

        try {
            const response = await fetch("/api/predict", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(payload)
            });

            let result = {};
            try {
                result = await response.json();
            } catch (parseError) {
                throw new Error("Server returned an invalid response.");
            }

            if (!response.ok) {
                const errorMessage = result.error || "Something went wrong while creating prediction.";
                showMessage(errorMessage, "error");
                return;
            }

            renderPrediction(result.prediction || {});
            renderVenues(result.recommended_venues || []);

            if (resultsSection) {
                resultsSection.classList.remove("hidden");
                resultsSection.scrollIntoView({
                    behavior: "smooth",
                    block: "start"
                });
            }

            showMessage("Prediction created successfully.", "success");
        } catch (error) {
            showMessage("Unable to connect to the server. Please try again.", "error");
            console.error(error);
        } finally {
            submitBtn.disabled = false;
            submitBtn.textContent = "Predict Attendance";
        }
    });

    if (ticketTypeField) {
        ticketTypeField.addEventListener("change", updateTicketPriceState);
    }

    updateTicketPriceState();
});

