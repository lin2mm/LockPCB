# Sciener 官网硬件产品目录页文字抄录

- Requested URL: http://sciener.cn/productionCenter/hardwareProducts
- Retry/result: `fetch_page` retrieved the requested path and resolved to **https://sciener.com/productionCenter/hardwareProducts**; page title “All Plans, Your Choice—Common PCBA—Sciener Smart”. The response contains copyright 2012–2026. This is the canonical/resolved URL returned by the fetch tool; no claims are made about unexposed HTML meta tags.
- Access-date provenance: shell UTC clock logged `2026-12-03 05:21:02 UTC` during this session. The session's system date says 2026-10-16; those clocks conflict. Do not interpret the page copyright as access timestamp. The `sources.csv` row records the shell UTC clock value and discrepancy is documented in CROSS_MODEL_HANDOFF.
- Evidence type: copied manufacturer catalog text, not independent measurement, PCB BOM, layer count, or sales availability check. Dimensions below preserve the labels and paired values the page publishes; for entries such as “125*60mm 12.1mm”, the second dimension is ambiguous and is not normalized.

## Catalog page product headings, models and page-listed sizes

| Page category/title | Model shown | Size text shown on page |
|---|---|---|
| BLE module | SN-9243 | 24.5*29 mm |
| WiFi module | SN-491 | 20*30.5 mm |
| Deadbolt lock PCBA | SN-138 | 52*70.5 mm; 43*60 mm |
| Deadbolt lock PCBA | SN-9274/378 | 40*54 mm; 42.8*63.5 mm |
| Apartment, home lock PCBA | SN-9284 | 42.5*70 mm; 26.6*9.5 mm |
| Apartment, home lock PCBA | SN-9149 | 60*41 mm; 70*42.5 mm |
| Apartment PCBA | SN-419 | 36*60 mm |
| Aluminum lock PCBA | SN-242 | 30*87.7 mm; 28*87.7 mm |
| Handle lock PCBA | SN-195 | 20*139.5 mm |
| Small lock PCBA | SN-9274 | 40*54 mm; 17*31 mm |
| Padlock PCBA | SN-275 | 16.9*26.9 mm |
| Home, hotel, apartment lock PCBA | SN-340 | 125*60 mm; 12.1 mm (as printed; second value incomplete/ambiguous) |
| Parking lock PCBA | SN-155 | 44*63 mm |
| Access control PCBA | SN-249 | 66.4*78 mm; 48.6*64.8 mm |
| Glass lock PCBA | SN-239 | 48*60 mm; 46*62 mm; 62.1*101 mm; 22.2*16.6 mm |
| Cat eye automatic lock PCBA | SN-466 | 36*102.5 mm; 42.5*58 mm |
| 3D face recognition PCBA | SN-400 | 50*78.5 mm; 42.5*58 mm |
| Wifi Lock PCBA | SN-465 | 50*81.5 mm |
| NB-IoT lock PCBA | SN-188/255 | 50*81.5 mm |
| Deadbolt lock | No model printed | 62.5*84.3 mm; 62.5*64 mm |
| Wooden door lock | No model printed | 47*60 mm; 55*55.3 mm; 15*41 mm |
| Hotel lock | No model printed | 48*66.5 mm; 48*53.2 mm |
| Access control lock | No model printed | 50*74.6 mm; 50*56.5 mm; 25*36 mm |
| Handle lock | No model printed | 28.5*143 mm |
| Cabinet lock | No model printed | 38*50 mm |
| Motherboard Safe lock | No model printed | 53.5*66 mm; 71*82 mm; 33*58 mm; 8*20 mm |
| Round ball lock motherboard | No model printed | 53.5 mm; 53.5 mm; 47.8*22 mm; 5*16 mm |
| Ball handle lock motherboard | No model printed | 29.5*50 mm; 23.2*48.2 mm; 8.7*12 mm |
| Smart Gateway G2 | G2 | No size listed in captured text |
| Wired gateway G3/G3P (PoE) | G3/G3P | No size listed in captured text |
| 4G gateway | G4 | No size listed in captured text |
| Card Issuer | E3 | No size listed in captured text |
| Card encoder | E4 | No size listed in captured text |
| Mobile credential / attendance | K2/K2F | No size listed in captured text |
| Mobile credential / attendance | K3/K3F/K3Q | No size listed in captured text |
| Remote | R1 | No size listed in captured text |
| Wireless Keypad | No model printed | No size listed in captured text |
| Card switch | ES2 | No size listed in captured text |
| Fingerprint Entry Device | F2 | No size listed in captured text |
| Key box | KB2/KB2F | No size listed in captured text |
| Door Sensor | DS2 | No size listed in captured text |
| Lift control | LC2 | No size listed in captured text |

The page’s explanatory text for G2/G3/G3P/G4 describes gateway roles; K2/K2F and K3/K3F/K3Q are described as phone-access products (with fingerprint/QR variants). Remote R1, wireless keypad, ES2 card switch, F2 fingerprint entry device, KB2/KB2F key box, DS2 door sensor and LC2 lift control are described as accessory/product lines. The page says “Products With Our Technology” work with Sciener software/integrated systems. These are manufacturer statements, not independent confirmation of the specific electronics inside each finished lock.

## What the page does not say

- It explicitly calls SN-9243 a BLE module and lists its 24.5×29 mm dimension. It does not identify its BLE chipset, module thickness, antenna design, pinout, firmware, RF certification, motor output or electrical operating envelope in the captured catalog text.
- The product label “PCBA” does not reveal a PCB stack-up, copper layers, BOM, MCU/driver/PMIC, or whether a listed paired size is one board or separate boards; that needs the product-detail page and/or original Sciener manual pages.
- No catalog dimensions can be compared directly to LockPCB's 14×50 mm board target without confirming which exact object is measured, orientation, connector/antenna keepouts and version.
