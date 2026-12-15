# DeID OCR pack

These files let DeID read scanned PDF pages **on this computer**. Nothing is sent over the network: DeID's Content-Security-Policy still blocks all connections (`connect-src 'none'`).

- Engine: Tesseract (tesseract.js-core 6.1.2, WebAssembly, LSTM + SIMD), Apache License 2.0 — see `LICENSE-tesseract.txt`.
- Languages: `chi_tra`, `chi_sim`, `vie`, `eng` (tessdata 4.0.0 best_int).
- Each file holds base64 parts; DeID checks every part against a SHA-256 hash built into `index.html` before use, so a modified pack is refused.

Offline use: keep this `ocr` folder next to `index.html`. If the browser does not load it automatically, use the "pick OCR pack files" button on step 01 and select the 7 `dz-ocr-*.js` files.
