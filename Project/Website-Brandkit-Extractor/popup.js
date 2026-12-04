
// 1. GET HTML ELEMENTS

const extractBtn = document.getElementById("extractBtn");
const statusText = document.getElementById("status");
const paletteContainer = document.getElementById("palette");
const sourceText = document.getElementById("source");
const jsonBtn = document.getElementById("jsonBtn");
const cssBtn = document.getElementById("cssBtn");

let currentPalette = [];
let currentSource = "";


// 2. EXTRACT WEBSITE COLORS

extractBtn.addEventListener("click", async () => {

    statusText.textContent = "Extracting colors...";
    paletteContainer.replaceChildren();

    try {

        const [tab] = await chrome.tabs.query({
            active: true,
            currentWindow: true
        });

        if (!tab || !tab.id || !tab.url ||
            !/^https?:\/\//i.test(tab.url)) {
            throw new Error("Please open a normal website.");
        }

        const results = await chrome.scripting.executeScript({
            target: { tabId: tab.id },
            func: extractPageColors
        });

        const result = results[0].result;

        currentPalette = result.palette;
        currentSource = result.source;

        sourceText.textContent = "Source: " + currentSource;

        displayPalette();

        statusText.textContent =
            currentPalette.length + " unique colors found.";

    } catch (error) {

        statusText.textContent = "Error: " + error.message;

    }

});


// 3. READ WEBSITE COLORS

function extractPageColors() {

    const colorCounts = new Map();

    function toHex(color) {

        const match = color.match(
            /^rgba?\(\s*([\d.]+)[,\s]+([\d.]+)[,\s]+([\d.]+)(?:\s*[,/]\s*([\d.]+)%?)?\s*\)$/i
        );

        if (!match) return null;

        const alpha = match[4] === undefined
            ? 1
            : Number(match[4]);

        if (alpha < 0.99) return null;

        const channels = match.slice(1, 4).map(Number);

        if (channels.some(value =>
            !Number.isFinite(value) ||
            value < 0 || value > 255
        )) {
            return null;
        }

        return "#" + channels.map(value =>
            Math.round(value).toString(16).padStart(2, "0")
        ).join("").toUpperCase();

    }


    function addColor(color, type) {

        const hex = toHex(color);

        if (!hex) return;

        if (!colorCounts.has(hex)) {

            colorCounts.set(hex, {
                hex: hex,
                count: 0,
                types: new Set()
            });

        }

        const item = colorCounts.get(hex);

        item.count++;
        item.types.add(type);

    }


    const elements = document.querySelectorAll("*");

    elements.forEach(element => {

        const style = window.getComputedStyle(element);

        if (
            style.display === "none" ||
            style.visibility === "hidden" ||
            Number(style.opacity) === 0 ||
            element.getClientRects().length === 0
        ) {
            return;
        }

        addColor(style.color, "Text");

        addColor(style.backgroundColor, "Background");

        addColor(style.borderTopColor, "Border");
        addColor(style.borderRightColor, "Border");
        addColor(style.borderBottomColor, "Border");
        addColor(style.borderLeftColor, "Border");

    });


    const palette = Array.from(colorCounts.values())
        .map(item => ({
            hex: item.hex,
            count: item.count,
            types: Array.from(item.types)
        }))
        .sort((a, b) => b.count - a.count);

    return {
        source: location.href,
        title: document.title,
        palette: palette
    };

}


// 4. DISPLAY COLOR PALETTE

function displayPalette() {

    paletteContainer.replaceChildren();

    currentPalette.forEach((color, index) => {

        const item = document.createElement("div");
        item.className = "color-item";

        const swatch = document.createElement("div");
        swatch.className = "swatch";
        swatch.style.backgroundColor = color.hex;

        const info = document.createElement("div");
        info.className = "color-info";

        const name = document.createElement("strong");
        name.textContent = color.hex;

        const details = document.createElement("p");

        details.textContent =
            "Occurrences: " + color.count +
            " | " + color.types.join(", ");

        const removeBtn = document.createElement("button");
        removeBtn.className = "remove-btn";
        removeBtn.textContent = "Remove";

        removeBtn.addEventListener("click", () => {

            currentPalette.splice(index, 1);

            displayPalette();

            statusText.textContent =
                currentPalette.length + " colors remaining.";

        });

        info.append(name, details);
        item.append(swatch, info, removeBtn);

        paletteContainer.appendChild(item);

    });

}


// 5. DOWNLOAD FILE FUNCTION

function downloadFile(content, filename, type) {

    const blob = new Blob([content], {
        type: type
    });

    const url = URL.createObjectURL(blob);

    const link = document.createElement("a");

    link.href = url;
    link.download = filename;

    link.click();

    setTimeout(() => URL.revokeObjectURL(url), 1000);

}


// 6. DOWNLOAD JSON

jsonBtn.addEventListener("click", () => {

    if (currentPalette.length === 0) {
        statusText.textContent = "Extract a palette first.";
        return;
    }

    const output = {
        project: "Website Brandkit Extractor",
        source: currentSource,
        extractedAt: new Date().toISOString(),
        note: "Estimated website color candidates.",
        colors: currentPalette
    };

    downloadFile(
        JSON.stringify(output, null, 4),
        "brandkit.json",
        "application/json"
    );

    statusText.textContent = "JSON downloaded.";

});


// 7. DOWNLOAD CSS

cssBtn.addEventListener("click", () => {

    if (currentPalette.length === 0) {
        statusText.textContent = "Extract a palette first.";
        return;
    }

    const variables = currentPalette.map((color, index) => {

        return `  --brand-color-${index + 1}: ${color.hex};`;

    });

    const css = `:root {\n${variables.join("\n")}\n}`;

    downloadFile(
        css,
        "brandkit.css",
        "text/css"
    );

    statusText.textContent = "CSS downloaded.";

});
s