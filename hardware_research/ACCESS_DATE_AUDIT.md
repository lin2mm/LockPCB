# Source and failed-link date audit

**Audit rule:** Each source row with recorded access date `2026-10-16` or `2026-12-03` and each failed-link row with recorded attempt date of either value was checked against available provenance. The precise raw timestamp cannot be independently recovered, so these date fields are marked **访问日期未核**. Former values are preserved in `previously_recorded_accessed_utc` or `previously_recorded_attempted_utc`, with per-row audit notes. Page publication dates are not access dates.

**Date conflict:** user/project date 2026-12-03 conflicts with the Arena session date 2026-10-16; sandbox UTC clock output was also 2026-12-03. These do not resolve historical access/attempt timestamps.

## Source access-date records

| Task | Prior 2026-10-16 | Prior 2026-12-03 |
|---|---:|---:|
| T1 | 10 | 4 |
| T10 | 7 | 0 |
| T11 | 10 | 2 |
| T12 | 8 | 2 |
| T13 | 6 | 0 |
| T14 | 1 | 0 |
| T15 | 2 | 0 |
| T16 | 4 | 0 |
| T17 | 0 | 6 |
| T2 | 8 | 0 |
| T3 | 11 | 2 |
| T4 | 7 | 0 |
| T5 | 10 | 0 |
| T6 | 3 | 0 |
| T7 | 8 | 2 |
| T8 | 7 | 0 |
| T9 | 5 | 1 |

Source row details:

| Task | ID | Title | URL | Prior value | Status |
|---|---|---|---|---|---|
| T1 | S1 | SwitchBot Lock Pro teardown/FCC analysis | https://reversetobuild.com/switchbot-lock-pro-teardown-fcc-analysis/ | 2026-10-16 | 访问日期未核 |
| T1 | S2 | FCC ID 2AKXB-W3500000 device/exhibits | https://fccid.io/2AKXB-W3500000 | 2026-10-16 | 访问日期未核 |
| T1 | S3 | FCC internal photo exhibit | https://fccid.io/2AKXB-W3500000/Internal-Photos/Internal-photo-7077761 | 2026-10-16 | 访问日期未核 |
| T1 | S4 | FCC-hosted SwitchBot manual exhibit | https://fccid.io/2AKXB-W3500000/User-Manual/UserManual-W3500000-7077764 | 2026-10-16 | 访问日期未核 |
| T1 | S5 | SwitchBot Lock Pro manual mirror | https://manuals.plus/switchbot/lock-pro-smart-digital-door-lock-for-keyless-entry-manual.pdf | 2026-10-16 | 访问日期未核 |
| T1 | S6 | FCC internal-photo exhibit details | https://fccid.io/2AKXB-W3500000/Internal-Photos/Internal-photo-7077761 | 2026-10-16 | 访问日期未核 |
| T1 | S7 | FCC external photos exhibit | https://fccid.io/2AKXB-W3500000/External-Photos/External-photos-7077763 | 2026-10-16 | 访问日期未核 |
| T1 | S8 | FCC user-manual exhibit | https://fccid.io/2AKXB-W3500000/User-Manual/UserManual-W3500000-7077764 | 2026-10-16 | 访问日期未核 |
| T1 | S9 | SwitchBot Lock Pro user manual mirror | https://manuals.plus/switchbot/lock-pro-smart-digital-door-lock-for-keyless-entry-manual | 2026-10-16 | 访问日期未核 |
| T1 | S10 | SwitchBot Lock Pro FCC analysis | https://reversetobuild.com/switchbot-lock-pro-teardown-fcc-analysis/ | 2026-10-16 | 访问日期未核 |
| T1 | S11 | FCC-hosted internal photo attachment 7077761 text view | https://fccid.io/ViewExhibitReport.cfm?id=7077761 | 2026-12-03 | 访问日期未核 |
| T1 | S12 | FCC-hosted external photo attachment 7077763 text view | https://fccid.io/ViewExhibitReport.cfm?id=7077763 | 2026-12-03 | 访问日期未核 |
| T1 | S13 | Reverse to Build Lock Pro analysis exact-URL retry | https://reversetobuild.com/switchbot-lock-pro-teardown-fcc-analysis/ | 2026-12-03 | 访问日期未核 |
| T1 | S14 | ReverseToBuild SwitchBot Lock Pro FCC analysis; search-index passage | https://reversetobuild.com/switchbot-lock-pro-teardown-fcc-analysis/ | 2026-12-03 | 访问日期未核 |
| T10 | S6 | Nuki motor blocked support | https://help.nuki.io/hc/en-001/articles/33845417966097-Resolve-the-Smart-Lock-s-motor-blocked-error | 2026-10-16 | 访问日期未核 |
| T10 | S8 | August jammed lock support | https://support.august.com/how-to-fix-a-jammed-lock-HyUsZJsqw | 2026-10-16 | 访问日期未核 |
| T10 | S10 | Yale Assure Lock 2 manual mirror | https://www.manualslib.com/manual/3355424/Yale-Assure-Lock-2.html | 2026-10-16 | 访问日期未核 |
| T10 | S11 | GlobalLockSummary machine-readable lock catalog | https://globallocksummary.pages.dev/data/catalog.json | 2026-10-16 | 访问日期未核 |
| T10 | S12 | GlobalLockSummary hardware adapter catalog | https://globallocksummary.pages.dev/zh/adapters.html | 2026-10-16 | 访问日期未核 |
| T10 | S13 | GlobalLockSummary US deadbolt entry | https://globallocksummary.pages.dev/zh/locks/us-deadbolt.html | 2026-10-16 | 访问日期未核 |
| T10 | S14 | ANSI standards catalog | https://www.ansi.org/standards | 2026-10-16 | 访问日期未核 |
| T11 | S18 | Keeppower NCR18500A listing | https://www.keeppower.com.cn/products_detail.php?id=534 | 2026-10-16 | 访问日期未核 |
| T11 | S19 | NCR18500A independent capacity test | https://www.thunderheartreviews.com/2019/07/panasonic-ncr18500a-2000mah-18500-test.html | 2026-10-16 | 访问日期未核 |
| T11 | S20 | Molicel INR-18650-P28A datasheet | https://cdn.shopify.com/s/files/1/0697/3395/files/INR18650P28A-V2-80093.pdf?v=1669048985 | 2026-10-16 | 访问日期未核 |
| T11 | S21 | Molicel IHR18650C datasheet | https://www.molicel.com/wp-content/uploads/DM_IHR18650C-V4-80073.pdf | 2026-10-16 | 访问日期未核 |
| T11 | S22 | Tenpower 32HE datasheet | https://www.tenpowercell.com/wp-content/uploads/2022/12/TP-INR18650-32HE-Product-Datasheet-v1.4.pdf | 2026-10-16 | 访问日期未核 |
| T11 | S14 | TI DRV8213 datasheet | https://www.ti.com/lit/ds/symlink/drv8213.pdf | 2026-10-16 | 访问日期未核 |
| T11 | S26 | NCR18500A product specification PDF mirror | https://overlander.co.uk/wp-content/uploads/2025/04/2040mAh_Li-Ion_Cell_Specification.pdf | 2026-10-16 | 访问日期未核 |
| T11 | S27 | NCR18500A capacity test | https://www.thunderheartreviews.com/2019/07/panasonic-ncr18500a-2000mah-18500-test.html | 2026-10-16 | 访问日期未核 |
| T11 | S28 | Keeppower 18500-A3 seller spec | https://www.akkuteile.de/en/18500-a3-li-ion-battery-3-6v-3-7v-with-2250mah-flat-positive-terminal_100509_3059 | 2026-10-16 | 访问日期未核 |
| T11 | S29 | Keeppower P1850C3 protected 18500 seller spec | https://www.nkon.nl/en/keeppower-18500-2300-mah-protected-4-5a.html | 2026-10-16 | 访问日期未核 |
| T11 | S30 | NCR18500A specification PDF text re-read | https://overlander.co.uk/wp-content/uploads/2025/04/2040mAh_Li-Ion_Cell_Specification.pdf | 2026-12-03 | 访问日期未核 |
| T11 | S31 | Panasonic NCR18500A capacity test report | https://secondlifestorage.com/index.php?threads/panasonic-ncr18500a-2000mah-18500-size-li-ion-cells-capacity-test.7629/ | 2026-12-03 | 访问日期未核 |
| T12 | S1 | Sciener official landing page | https://sciener.cn/ | 2026-10-16 | 访问日期未核 |
| T12 | S2 | Sciener hardware products catalog | https://sciener.com/productionCenter/hardwareProducts | 2026-10-16 | 访问日期未核 |
| T12 | S3 | Sciener developer documentation/open platform | https://open.sciener.com/ | 2026-10-16 | 访问日期未核 |
| T12 | S4 | OnMicro OM6621F product page | https://www.onmicro.com.cn/enBLE/86.html | 2026-10-16 | 访问日期未核 |
| T12 | S5 | OnMicro OM6621P product page | https://www.onmicro.com.cn/BLE/643.html | 2026-10-16 | 访问日期未核 |
| T12 | S6 | OnMicro BLE application solution: fingerprint lock | https://www.onmicro.com.cn/cpbd/162.html | 2026-10-16 | 访问日期未核 |
| T12 | S7 | OnMicro OM6626 product page | https://www.onmicro.com.cn/enBLE/406.html | 2026-10-16 | 访问日期未核 |
| T12 | S8 | 赛脑主板技术手册202304-PCB.pdf | https://drive.google.com/file/d/1zH--lBVYl9QrjViGLL6x3ztrg9ALT6Iq/view?usp=drivesdk | 2026-10-16 | 访问日期未核 |
| T12 | S9 | Sciener official hardware products directory (resolved URL) | https://sciener.com/productionCenter/hardwareProducts | 2026-12-03 | 访问日期未核 |
| T12 | S10 | Sciener 202304 PCB manual text extraction re-read via connected Drive | https://drive.google.com/file/d/1zH--lBVYl9QrjViGLL6x3ztrg9ALT6Iq/view?usp=drivesdk | 2026-12-03 | 访问日期未核 |
| T13 | S1 | TI TPS7A02 product page | https://www.ti.com/product/TPS7A02 | 2026-10-16 | 访问日期未核 |
| T13 | S2 | TI TPS7A02 datasheet | https://www.ti.com/lit/ds/symlink/tps7a02.pdf | 2026-10-16 | 访问日期未核 |
| T13 | S3 | TI TLV755P product page | https://www.ti.com/product/TLV755P | 2026-10-16 | 访问日期未核 |
| T13 | S4 | TI TLV755P datasheet | https://www.ti.com/lit/ds/symlink/tlv755p.pdf | 2026-10-16 | 访问日期未核 |
| T13 | S5 | TI TPS62840 product page | https://www.ti.com/product/TPS62840 | 2026-10-16 | 访问日期未核 |
| T13 | S6 | TI TPS62840 datasheet | https://www.ti.com/lit/ds/symlink/tps62840.pdf | 2026-10-16 | 访问日期未核 |
| T14 | S1 | LockPCB hardware research index | ../INDEX_TREE.md | 2026-10-16 | 访问日期未核 |
| T15 | S1 | TI E-latch design overview | https://www.ti.com/lit/wp/stda040/stda040.pdf | 2026-10-16 | 访问日期未核 |
| T15 | S2 | Renesas smart-lock motor driver application note | https://www.renesas.com/en/document/apn/cm-298-smart-lock-motor-driver-battery-discharge-compensation | 2026-10-16 | 访问日期未核 |
| T16 | S1 | T14 validation gates | ../T14_待验证项/README.md | 2026-10-16 | 访问日期未核 |
| T16 | S2 | T15 oscilloscope plan | ../T15_示波器验证方案/README.md | 2026-10-16 | 访问日期未核 |
| T16 | S3 | T7 candidate-driver evidence | ../T7_软启动与限流方案/detailed.md | 2026-10-16 | 访问日期未核 |
| T16 | S4 | T11 cell-variant evidence | ../T11_18500_18650共板电源/detailed.md | 2026-10-16 | 访问日期未核 |
| T17 | S1 | FCC ID exhibit index 2AKXB-W3500000 | https://fccid.io/2AKXB-W3500000/Internal-Photos/Internal-photo-7077761 | 2026-12-03 | 访问日期未核 |
| T17 | S2 | FCC-hosted internal photo PDF/text view 7077761 | https://fccid.io/ViewExhibitReport.cfm?id=7077761 | 2026-12-03 | 访问日期未核 |
| T17 | S3 | FCC-hosted external photo attachment 7077763 | https://fccid.io/ViewExhibitReport.cfm?id=7077763 | 2026-12-03 | 访问日期未核 |
| T17 | S4 | Sciener official PCBA product directory | https://sciener.com/productionCenter/hardwareProducts | 2026-12-03 | 访问日期未核 |
| T17 | S5 | FCC-hosted attachment 7077761 direct text layer | https://apps.fcc.gov/eas/GetApplicationAttachment.html?id=7077761 | 2026-12-03 | 访问日期未核 |
| T17 | S6 | FCC-hosted attachment 7077763 direct text layer | https://apps.fcc.gov/eas/GetApplicationAttachment.html?id=7077763 | 2026-12-03 | 访问日期未核 |
| T2 | S6 | Nuki motor blocked support | https://help.nuki.io/hc/en-001/articles/33845417966097-Resolve-the-Smart-Lock-s-motor-blocked-error | 2026-10-16 | 访问日期未核 |
| T2 | S7 | Nuki power FAQ | https://help.nuki.io/hc/en-001/sections/360005064817-FAQ | 2026-10-16 | 访问日期未核 |
| T2 | S8 | August jammed lock support | https://support.august.com/how-to-fix-a-jammed-lock-HyUsZJsqw | 2026-10-16 | 访问日期未核 |
| T2 | S9 | August troubleshooting index | https://support.august.com/categories/troubleshooting-BJm79bCKU | 2026-10-16 | 访问日期未核 |
| T2 | S10 | Yale Assure Lock 2 manual mirror | https://www.manualslib.com/manual/3355424/Yale-Assure-Lock-2.html | 2026-10-16 | 访问日期未核 |
| T2 | S12 | Aqara U200 FAQ mirror | https://www.manualslib.com/manual/3906742/Aqara-U200.html | 2026-10-16 | 访问日期未核 |
| T2 | S13 | Lockin Veno manual PDF | https://m.media-amazon.com/images/I/815rHMo6POL.pdf | 2026-10-16 | 访问日期未核 |
| T2 | S14 | TI DRV8213 datasheet | https://www.ti.com/lit/ds/symlink/drv8213.pdf | 2026-10-16 | 访问日期未核 |
| T3 | S2 | FCC ID 2AKXB-W3500000 device/exhibits | https://fccid.io/2AKXB-W3500000 | 2026-10-16 | 访问日期未核 |
| T3 | S3 | FCC internal photo exhibit | https://fccid.io/2AKXB-W3500000/Internal-Photos/Internal-photo-7077761 | 2026-10-16 | 访问日期未核 |
| T3 | S6 | Nuki motor blocked support | https://help.nuki.io/hc/en-001/articles/33845417966097-Resolve-the-Smart-Lock-s-motor-blocked-error | 2026-10-16 | 访问日期未核 |
| T3 | S8 | August jammed lock support | https://support.august.com/how-to-fix-a-jammed-lock-HyUsZJsqw | 2026-10-16 | 访问日期未核 |
| T3 | S10 | Yale Assure Lock 2 manual mirror | https://www.manualslib.com/manual/3355424/Yale-Assure-Lock-2.html | 2026-10-16 | 访问日期未核 |
| T3 | S11 | Aqara U200 manual archive | https://archive.org/details/en-u-200-user-manual-2024-0624 | 2026-10-16 | 访问日期未核 |
| T3 | S23 | FCC equipment authorization lookup | https://www.fcc.gov/oet/ea/fccid | 2026-10-16 | 访问日期未核 |
| T3 | S24 | Yale Linus L2 brochure | https://www.yalehome.com/it/en/content-fragments/products/smart-security-ecosystem/smart-locks/linus-smart-lock-l2/documents/Yale_LinusL2_Brochure_ENG_2025_03.pdf | 2026-10-16 | 访问日期未核 |
| T3 | S25 | Philips 3000 Series retrofit lock manual mirror | https://manuals.plus/m/9d3a1a8902dfe29388a1fb0df306360ff4ac919d574d61f1581d5120389dbb77 | 2026-10-16 | 访问日期未核 |
| T3 | S26 | Philips 3000 Series product page | https://us.homeaccess.philips/products/philips-3000-series-wi-fi-retrofit-lock?variant=47024567648559 | 2026-10-16 | 访问日期未核 |
| T3 | S27 | August Smart Lock teardown report | https://www.cnet.com/home/smart-home/break-it-down-a-lock-with-brains/ | 2026-10-16 | 访问日期未核 |
| T3 | S12 | ProBots Yale/Philips teardown article exact URL retry | https://tutorials.probots.co.in/diy-smart-lock-yale-philips-teardown/ | 2026-12-03 | 访问日期未核 |
| T3 | S13 | Reverse to Build Lock Pro analysis exact-URL retry | https://reversetobuild.com/switchbot-lock-pro-teardown-fcc-analysis/ | 2026-12-03 | 访问日期未核 |
| T4 | S6 | Nuki motor blocked support | https://help.nuki.io/hc/en-001/articles/33845417966097-Resolve-the-Smart-Lock-s-motor-blocked-error | 2026-10-16 | 访问日期未核 |
| T4 | S8 | August jammed lock support | https://support.august.com/how-to-fix-a-jammed-lock-HyUsZJsqw | 2026-10-16 | 访问日期未核 |
| T4 | S9 | August troubleshooting index | https://support.august.com/categories/troubleshooting-BJm79bCKU | 2026-10-16 | 访问日期未核 |
| T4 | S10 | Yale Assure Lock 2 manual mirror | https://www.manualslib.com/manual/3355424/Yale-Assure-Lock-2.html | 2026-10-16 | 访问日期未核 |
| T4 | S14 | SwitchBot lock jamming and battery anecdote thread | https://www.reddit.com/r/TrySwitchBot/comments/19dnrol/Switchbot_Lock_jamming_battery_issue/ | 2026-10-16 | 访问日期未核 |
| T4 | S15 | Nuki Motor Blocked anecdote thread | https://www.reddit.com/r/Nuki/comments/1u01hsg/Motor_Blocked_Again_a_nightmare/ | 2026-10-16 | 访问日期未核 |
| T4 | S16 | Renesas smart lock reference | https://www.renesas.com/en/document/apn/cm-298-smart-lock-motor-driver-battery-discharge-compensation | 2026-10-16 | 访问日期未核 |
| T5 | S14 | TI DRV8213 datasheet | https://www.ti.com/lit/ds/symlink/drv8213.pdf | 2026-10-16 | 访问日期未核 |
| T5 | S15 | TI DRV821x/DRV823x EVM guide | https://www.ti.com/lit/ug/slvuco1a/slvuco1a.pdf | 2026-10-16 | 访问日期未核 |
| T5 | S18 | Keeppower NCR18500A listing | https://www.keeppower.com.cn/products_detail.php?id=534 | 2026-10-16 | 访问日期未核 |
| T5 | S19 | NCR18500A independent capacity test | https://www.thunderheartreviews.com/2019/07/panasonic-ncr18500a-2000mah-18500-test.html | 2026-10-16 | 访问日期未核 |
| T5 | S20 | Molicel INR-18650-P28A datasheet | https://cdn.shopify.com/s/files/1/0697/3395/files/INR18650P28A-V2-80093.pdf?v=1669048985 | 2026-10-16 | 访问日期未核 |
| T5 | S21 | Molicel IHR18650C datasheet | https://www.molicel.com/wp-content/uploads/DM_IHR18650C-V4-80073.pdf | 2026-10-16 | 访问日期未核 |
| T5 | S22 | Tenpower 32HE datasheet | https://www.tenpowercell.com/wp-content/uploads/2022/12/TP-INR18650-32HE-Product-Datasheet-v1.4.pdf | 2026-10-16 | 访问日期未核 |
| T5 | S23 | Renesas smart-lock motor driver application note | https://www.renesas.com/en/document/apn/cm-298-smart-lock-motor-driver-battery-discharge-compensation | 2026-10-16 | 访问日期未核 |
| T5 | S24 | Pololu 100:1 Micro Metal Gearmotor HP 6V | https://www.pololu.com/product/1101 | 2026-10-16 | 访问日期未核 |
| T5 | S25 | TI E-latch design overview | https://www.ti.com/lit/wp/stda040/stda040.pdf | 2026-10-16 | 访问日期未核 |
| T6 | S14 | TI DRV8213 datasheet | https://www.ti.com/lit/ds/symlink/drv8213.pdf | 2026-10-16 | 访问日期未核 |
| T6 | S16 | TI DRV8213 product page | https://www.ti.com/product/DRV8213 | 2026-10-16 | 访问日期未核 |
| T6 | S17 | Renesas RAA227063 application overview | https://www.renesas.com/en/document/apn/raa227063-application-overview | 2026-10-16 | 访问日期未核 |
| T7 | S14 | TI DRV8213 datasheet | https://www.ti.com/lit/ds/symlink/drv8213.pdf | 2026-10-16 | 访问日期未核 |
| T7 | S15 | TI DRV821x/DRV823x EVM guide | https://www.ti.com/lit/ug/slvuco1a/slvuco1a.pdf | 2026-10-16 | 访问日期未核 |
| T7 | S17 | Renesas RAA227063 application overview | https://www.renesas.com/en/document/apn/raa227063-application-overview | 2026-10-16 | 访问日期未核 |
| T7 | S9 | TI DRV8212 product page/datasheet entry | https://www.ti.com/product/DRV8212 | 2026-10-16 | 访问日期未核 |
| T7 | S10 | TI DRV8837 product page | https://www.ti.com/product/DRV8837 | 2026-10-16 | 访问日期未核 |
| T7 | S11 | TI DRV8838 product page | https://www.ti.com/product/DRV8838 | 2026-10-16 | 访问日期未核 |
| T7 | S12 | Toshiba TC78H660FTG product page | https://toshiba.semicon-storage.com/us/semiconductor/product/motor-driver-ics/brushed-dc-motor-driver-ics/detail.TC78H660FTG.html | 2026-10-16 | 访问日期未核 |
| T7 | S13 | L9110 datasheet mirror | https://www.elecrow.com/download/datasheet-l9110.pdf | 2026-10-16 | 访问日期未核 |
| T7 | S18 | TI DRV8214 datasheet | https://www.ti.com/lit/ds/symlink/drv8214.pdf | 2026-12-03 | 访问日期未核 |
| T7 | S19 | TI DRV8234 datasheet | https://www.ti.com/lit/ds/symlink/drv8234.pdf | 2026-12-03 | 访问日期未核 |
| T8 | S2 | FCC ID 2AKXB-W3500000 device/exhibits | https://fccid.io/2AKXB-W3500000 | 2026-10-16 | 访问日期未核 |
| T8 | S3 | FCC internal photo exhibit | https://fccid.io/2AKXB-W3500000/Internal-Photos/Internal-photo-7077761 | 2026-10-16 | 访问日期未核 |
| T8 | S6 | Nuki motor blocked support | https://help.nuki.io/hc/en-001/articles/33845417966097-Resolve-the-Smart-Lock-s-motor-blocked-error | 2026-10-16 | 访问日期未核 |
| T8 | S8 | August jammed lock support | https://support.august.com/how-to-fix-a-jammed-lock-HyUsZJsqw | 2026-10-16 | 访问日期未核 |
| T8 | S10 | Yale Assure Lock 2 manual mirror | https://www.manualslib.com/manual/3355424/Yale-Assure-Lock-2.html | 2026-10-16 | 访问日期未核 |
| T8 | S11 | Aqara U200 manual archive | https://archive.org/details/en-u-200-user-manual-2024-0624 | 2026-10-16 | 访问日期未核 |
| T8 | S23 | FCC equipment authorization lookup | https://www.fcc.gov/oet/ea/fccid | 2026-10-16 | 访问日期未核 |
| T9 | S6 | Nuki motor blocked support | https://help.nuki.io/hc/en-001/articles/33845417966097-Resolve-the-Smart-Lock-s-motor-blocked-error | 2026-10-16 | 访问日期未核 |
| T9 | S8 | August jammed lock support | https://support.august.com/how-to-fix-a-jammed-lock-HyUsZJsqw | 2026-10-16 | 访问日期未核 |
| T9 | S10 | Yale Assure Lock 2 manual mirror | https://www.manualslib.com/manual/3355424/Yale-Assure-Lock-2.html | 2026-10-16 | 访问日期未核 |
| T9 | S12 | Yale Linus L2 brochure | https://www.yalehome.com/it/en/content-fragments/products/smart-security-ecosystem/smart-locks/linus-smart-lock-l2/documents/Yale_LinusL2_Brochure_ENG_2025_03.pdf | 2026-10-16 | 访问日期未核 |
| T9 | S13 | Yale Linus L2 compatibility checker | https://www.yalehome.com/ae/en/support/product-support/smart-door-lock-support/yale-linus-smart-lock-l2/getting-started/linus-compatibility-checker | 2026-10-16 | 访问日期未核 |
| T9 | S14 | ProBots Yale/Philips teardown article exact URL retry | https://tutorials.probots.co.in/diy-smart-lock-yale-philips-teardown/ | 2026-12-03 | 访问日期未核 |

## Failed-link attempted-date records

| Task | Prior 2026-10-16 | Prior 2026-12-03 |
|---|---:|---:|
| T1 | 2 | 3 |
| T10 | 1 | 0 |
| T3 | 0 | 16 |
| T9 | 0 | 1 |

Failed-link row details:

| Task | URL | Tool/stage | Prior value | Status |
|---|---|---|---|---|
| T1 | https://reversetobuild.com/switchbot-lock-pro-teardown-fcc-analysis/ | fetch_page | 2026-10-16 | 访问日期未核 |
| T1 | https://reversetobuild.com/switchbot-lock-pro-teardown-fcc-analysis/ | fetch_page | 2026-10-16 | 访问日期未核 |
| T1 | https://reversetobuild.com/switchbot-lock-pro-teardown-fcc-analysis/ | fetch_page | 2026-12-03 | 访问日期未核 |
| T1 | https://reversetobuild.com/teardown/switchbot-lock-pro-teardown-fcc-analysis/ | fetch_page | 2026-12-03 | 访问日期未核 |
| T1 | https://web.archive.org/web/*/https://reversetobuild.com/teardown/switchbot-lock-pro-teardown-fcc-analysis/ | fetch_page | 2026-12-03 | 访问日期未核 |
| T10 | https://globallocksummary.pages.dev/catalog.json | fetch_page | 2026-10-16 | 访问日期未核 |
| T3 | https://tutorials.probots.co.in/diy-smart-lock-yale-philips-teardown/ | fetch_page | 2026-12-03 | 访问日期未核 |
| T3 | https://www.tutorials.probots.co.in/diy-smart-lock-yale-philips-teardown/ | fetch_page | 2026-12-03 | 访问日期未核 |
| T3 | http://tutorials.probots.co.in/diy-smart-lock-yale-philips-teardown/ | fetch_page | 2026-12-03 | 访问日期未核 |
| T3 | https://tutorials.probots.co.in/diy-smart-lock-yale-philips-teardown/?amp=1 | fetch_page | 2026-12-03 | 访问日期未核 |
| T3 | https://tutorials.probots.co.in/diy-smart-lock-yale-philips-teardown/amp/ | fetch_page | 2026-12-03 | 访问日期未核 |
| T3 | https://tutorials.probots.co.in/diy-smart-lock-yale-philips-teardown/?output=1 | fetch_page | 2026-12-03 | 访问日期未核 |
| T3 | https://tutorials.probots.co.in/ | fetch_page | 2026-12-03 | 访问日期未核 |
| T3 | https://tutorials.probots.co.in/wp-json/ | fetch_page | 2026-12-03 | 访问日期未核 |
| T3 | https://tutorials.probots.co.in/diy-smart-lock-yale-philips-teardown/ | metadata inspection | 2026-12-03 | 访问日期未核 |
| T3 | https://web.archive.org/web/*/https://tutorials.probots.co.in/diy-smart-lock-yale-philips-teardown/ | fetch_page | 2026-12-03 | 访问日期未核 |
| T3 | site:tutorials.probots.co.in/diy-smart-lock-yale-philips-teardown/ | web_search | 2026-12-03 | 访问日期未核 |
| T3 | "diy-smart-lock-yale-philips-teardown" | web_search | 2026-12-03 | 访问日期未核 |
| T3 | "DIY Smart Lock Yale Philips Teardown" ProBots | web_search | 2026-12-03 | 访问日期未核 |
| T3 | site:youtube.com ProBots Yale Philips smart lock teardown | web_search | 2026-12-03 | 访问日期未核 |
| T3 | https://reversetobuild.com/teardown/switchbot-lock-pro-teardown-fcc-analysis/ | fetch_page + web_search + archive | 2026-12-03 | 访问日期未核 |
| T3 | https://reversetobuild.com/switchbot-lock-pro-teardown-fcc-analysis/ | web_search indexed result | 2026-12-03 | 访问日期未核 |
| T9 | https://tutorials.probots.co.in/diy-smart-lock-yale-philips-teardown/ | multi-step retry log | 2026-12-03 | 访问日期未核 |

Rows whose values did not match these two dates were not changed. Each task CSV retains source/evidence/retry details; this audit changes only the confidence assigned to timestamps, not the events or evidence.


## Continuation entries (this pass; not included in historical 149-row snapshot above)

|Task|ID|New evidence / failed attempt|URL or path|Recorded access/attempt date|Clock provenance and caveat|
|---|---|---|---|---|---|
|T1|S15|FCC internal rendered pages visually reviewed 7/7|https://apps.fcc.gov/eas/GetApplicationAttachment.html?id=7077761|访问日期未核|Sandbox UTC sample 2026-12-03T09:37:56Z; exact render time unavailable; Arena session date 2026-10-16 conflicts. See source row.|
|T1|failed-link (new row)|Correct ReverseToBuild URL direct fetch failed|https://reversetobuild.com/teardown/switchbot-lock-pro-teardown-fcc-analysis/|访问日期未核|Earlier handoff records sandbox `date -u` sample 2026-12-03T09:35:48Z after result; current continuation sampled 09:37:56Z. Exact invocation time unavailable; do not treat sample as server timestamp.|
|T17|S7|SwitchBot official battery table|https://support.switch-bot.com/hc/en-us/articles/9744936851863-What-Batteries-Should-I-Use-With-My-SwitchBot-Devices|访问日期未核|fetch_page succeeded this pass; sandbox clock sampled 2026-12-03T09:37:56Z; exact request timestamp unavailable; Arena/system date conflict.|
|T17|S8|August official FAQ|https://support.august.com/august-wi-fi-smart-lock-faq-rk6RzQ5YI|访问日期未核|fetch_page succeeded this pass; clock provenance as above.|
|T17|S9|Yale Approach official page|https://shopyalehome.com/pages/yale-approach-lock-with-wi-fi|访问日期未核|fetch_page succeeded this pass; clock provenance as above.|
|T17|S10|Yale Approach product detail|https://shopyalehome.com/products/yale-approach-lock-with-wi-fi-and-keypad|访问日期未核|fetch_page succeeded this pass; clock provenance as above.|
|T17|S11–S12|Nuki Pro/Ultra official pages|https://nuki.io/en/products/smart-lock-pro-5th-gen ; https://nuki.io/en/products/smart-lock-ultra|访问日期未核|fetch_page succeeded this pass; clock provenance as above.|
|T17|S13|Aqara U200 EU official page|https://eu.aqara.com/en-eu/products/aqara-smart-lock-u200|访问日期未核|fetch_page succeeded this pass; clock provenance as above.|

The NCR18500A specification PDF was re-fetched via its existing T11 S26 source; its existing historical date remains `访问日期未核` and its data extraction is supplemental, not a newly invented source ID. All prior 2026-10-16/2026-12-03 values remain preserved in their original audit fields.
