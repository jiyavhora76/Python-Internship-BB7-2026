
# Website Brandkit Extractor

## Student Details

- Student Name: Jiya Inayatbhai Vhora
- SPU ID: 2024008413
- Project Type: Browser Extension

## 1. Introduction

Website Brandkit Extractor is a Chrome browser extension
that extracts visible colors from websites and generates
an editable color palette.

## 2. Objectives

- Extract website colors.
- Identify text and background colors.
- Convert colors into HEX format.
- Group repeated colors.
- Rank colors by frequency.
- Export palettes in JSON and CSS formats.

## 3. Technologies Used

- HTML
- CSS
- JavaScript
- Chrome Extension API
- JSON

## 4. Main Features

1. Website color extraction.
2. Color normalization.
3. Repeated color counting.
4. Color palette preview.
5. Remove unwanted colors.
6. JSON export.
7. CSS export.

## 5. Project Files

- manifest.json: Extension configuration.
- popup.html: User interface.
- popup.css: Interface design.
- popup.js: Color extraction and processing.
- README.md: Project documentation.

## 6. Installation

1. Open Google Chrome.
2. Visit chrome://extensions/.
3. Enable Developer Mode.
4. Click Load unpacked.
5. Select the project folder.
6. Open any normal website.
7. Click the extension icon.
8. Click Extract Website Colors.

## 7. Export Options

JSON: Saves the extracted palette as structured data.

CSS: Saves the colors as reusable CSS variables.

## 8. Permissions

activeTab: Allows access to the active tab after user interaction.

scripting: Allows JavaScript execution on the active tab.

## 9. Limitations

- Image colors are not extracted.
- Gradient colors are not fully processed.
- Hidden elements are ignored.
- Advertisements can affect the palette.
- Extracted colors are not verified official brand colors.

## 10. Future Enhancements

- Color naming.
- Copy HEX codes.
- PDF export.
- Gradient extraction.
- Advanced CSS parsing.
- Palette comparison.

## 11. Conclusion

Website Brandkit Extractor helps designers and developers
discover website color combinations and export them
for reuse in their projects.
