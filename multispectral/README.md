# Voynich multispectral images

The [public imaging collection](https://drive.google.com/drive/folders/1mNQGKQDSCR4M_c2M2JrsU5soghvYwMig) covers ten manuscript faces photographed in 2014. The table links to a processed JPEG for each face. Original filenames are preserved. Each row points to several photographs of the same piece of parchment.

| Folio | Open a processed detail or page | Raw TIFFs | Of which transmitted light | All processed views | Colour references |
|---|---|---:|---:|---:|---:|
| f1r | [Right margin](f1r/processed/Voynich_001r_bands01-22_RF+FL_cal_med3+box51x5_bad_22bands_blueRoI_RH_margin_shiftdif_MNF_R+3_G-4_B-5_scga.jpg) | [38](f1r/raw/) | 0 | [4](f1r/processed/) | 0 |
| f8r | [View image](f8r/processed/Voynich_008r_bands01-22_RF+FL_redRoI_RF+FL_cal_med3+box101x3_bad_22bands_blueRoI_TR_PCA-1_scl2.jpg) | [46](f8r/raw/) | 8 | [1](f8r/processed/) | 2 |
| f17r | [View image](f17r/processed/Voynich_17r_RF+FL_redRoI_cal_med3+box101x3_bad_22bands_greenRoI_TC_shiftdif_MNF_R+8_G+9_B-10_scga_hue-80_sat-50.jpg) | [38](f17r/raw/) | 0 | [2](f17r/processed/) | 0 |
| f26r | [View image](f26r/processed/Voynich_26r_b01-b22_RF+FL_redRoI_cal_med3+box101x3_bad_22bands_greenRoI_top_shiftdif_MNF_R-3_G-5_B-7_scga.jpg) | [38](f26r/raw/) | 0 | [3](f26r/processed/) | 0 |
| f47r | [View image](f47r/processed/Voynich_47r_redRoI_RF+FL_cal_med3+box101x3_bad_22bands_greenRoI_TC_shiftdif_MNF_R+10_G-11_B-12_scga_hue180_R-G+B+.jpg) | [38](f47r/raw/) | 0 | [2](f47r/processed/) | 0 |
| f70v1 | [View image](f70v1/processed/Voynich_070v1_bands01-22_RF+FL_cal_med3_R13G15B17_FL-U.jpg) | [46](f70v1/raw/) | 8 | [7](f70v1/processed/) | 2 |
| f71r | [View image](f71r/processed/Voynich_071r_bands01-22_RF+FL_cal_med3_PCA_stats_070v_R1G2B4.jpg) | [46](f71r/raw/) | 8 | [11](f71r/processed/) | 2 |
| f93r | [View image](f93r/processed/Voynich_093r_bands01-22_RF+FL_cal_med3_R12G5B7.jpg) | [46](f93r/raw/) | 8 | [1](f93r/processed/) | 2 |
| f102v1 | [View image](f102v1/processed/Voynich_102v1_bands01-22_RF+FL_redRoI_RF+FL_cal_med3+box101x3_bad_R+5_G+4_B+1_zml2.jpg) | [46](f102v1/raw/) | 8 | [1](f102v1/processed/) | 2 |
| f116v | [View image](f116v/processed/Voynich_116v_bands01-22_RF+FL_cal_faded_text_RB+UV_FL_8bands_PCA_R-1G-2B3_hue+20b_r90_BW_as_L_RGB.jpg) | [46](f116v/raw/) | 8 | [6](f116v/processed/) | 2 |

## How to use the files

- **raw** contains the 16-bit TIFF captures. Codes in the filenames identify the illumination or filters. For example, MB365UV, MB625RD and MB940IR are ultraviolet, red and infrared exposures. TX marks transmitted light. Several captures can share a code. Keep their capture numbers separate.
- **processed** contains TIFFs and JPEGs supplied by the imaging project. Colours in composites can represent combinations of wavelengths. Apparent gaps and joins can change with processing, focus, alignment or show-through.
- **rgb** and **lab** contain reference colour JPEGs and TIFFs for six faces. On f71r the same JPEG occurs in two source folders and has the same hash. Both entries are preserved.
- For ordinary light, see the [Yale image index](../index.csv). Check orientation and scale before comparing coordinates. The archive follows the supplied foldout panel names.
- On **f1r** the right margin means the strip along the outside edge of the first leaf, front side. The top part of the notes can be compared in the [Yale scan](../images/003_1r_1006076.tif) at x 2327–2692, y 436–1195 and the processed margin JPEG linked above at x 3920–4539, y 1450–2804. Coordinates start from zero at the upper left. [Offline copy](references/davis-2024/index.html) · [Davis discusses the columns and show-through](https://manuscriptroadtrip.wordpress.com/2024/09/08/multispectral-imaging-and-the-voynich-manuscript/).

## Provenance

Downloaded 17 December 2026. All 479 source files match their expected byte counts and SHA-256 digests, totalling 45,155,610,127 bytes. They include 428 raw captures, 38 processed images, 12 colour references and the original instructions. Ten files came from the listed mirrors. The six sets of transmitted-light exposures comprise 48 raw files.

For the interpretation of f1r and f26r, see [Lisa Fagin Davis’s illustrated account](references/davis-2024/index.html), [original web page](https://manuscriptroadtrip.wordpress.com/2024/09/08/multispectral-imaging-and-the-voynich-manuscript/) and [media sources and checksums](references/davis-2024/sources.csv). The local reading copy uses 19 images and six video clips. The unmodified HTML is kept separately for provenance.

[Original instructions](documentation/READ%20ME.pdf) · [Source manifest](lazarus.csv) · [Local verification](verification.csv)

Beinecke Rare Book & Manuscript Library MS 408. When using an image give its folio number and credit **The Lazarus Project and The Chester F. Carlson Center for Imaging Science at Rochester Institute of Technology**.

The source manifest (SHA-256 `77e306db30f277a4b8884e6263e0152359e5ad461bc6efa9e3a57734591e83b0`) is from [Alex Bouchard’s repository, revision 816e49d](https://github.com/alxbouchard/voynich-research/blob/816e49d80f5451d258511b551060feb070ea9d41/sources/lazarus.csv). It supplies public file addresses, byte counts and SHA-256 values. The local verification table records the relative path and outcome for each file. A checksum match validates file identity. It says nothing about a particular reading of the handwriting.
