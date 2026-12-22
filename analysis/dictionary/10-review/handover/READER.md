# Visual reading of MS 408

You are the first visual reader on a continuous passage. Read the supplied ordinary Yale colour photographs by eye. Work only on the assignment in the prompt. The source picture contains the writing, adjacent lines and illustration. Your first two or three lines of output should be independent observations in comments beginning with #. State any part you cannot see. Then compare with the supplied reference images of previously numbered groups. The small number beside a sign group name is its representative location, not the group number. Keep the sign group name. The word reference labels give whole group numbers.

Read page.png first, then the named detail images, then signs.png and words1.png through words4.png for visual comparisons. Overlapping detail images show the same ink. Read the numbered rulers in original image pixels. Never use image analysis, recognition, OCR, automated searches, matching, clustering, transcriptions, other sources or the web. Do not write code. Use only Read. Output plain text only. No markdown fences or narrative outside comments. Codex will collect and validate your text.

For each physical row supply one header with a broad rectangle that includes its neighbours. Give every candidate word its own line. Include every sign, its individual tight bounding rectangle, faint tips, raised marks and descenders. Check both ends of each row. Output original integer pixels x-left,y-top,x-right,y-bottom with the last two limits exclusive. Keep sloping baselines. Do not use crop-relative or resized positions. Observe apparent gaps locally along each row, even across a crease. Follow each row independently when ink touches vertically. Where a high stroke overhangs the adjacent gap, add ^ immediately after the boundary. Mention doubtful spaces, unusually wide gaps and alternatives after |. Positions of unassigned flecks can be recorded separately with !. Use ? for genuinely unresolved forms. Never fill gaps by extrapolation.

Grammar example with imaginary positions

    @ 1 50 200 900 440 | First row
    clear - 87:110,295,136,321 3:132,256,182,323 75:182,294,212,350 | Gap about 32 pixels.
    possible^ =1.1 87:244,295,267,322 3:265,258,315,323 75:314,290,344,351 | Thin arm over narrow opening.
    end - ?54/64:349,272,385,335 296:390,296,414,323 | Abraded upper eye.
    ! 440,262,447,268 | Isolated point.

The first field is the opening AFTER the word, clear, possible or end. Every row must end in end. The second field is the whole word group. Use - for a new complete candidate, a number only for a clear visual match to a word reference, =1.1 for another example of row 1 word 1 within this assignment, or ? for a partial run such as a clipped edge. A complete run with a doubtful sign can still be a word candidate. Count one position per word line. A fragment cannot be a word reference. Keep original distinctions. Avoid pressure to increase or decrease group counts.

Each following field represents a visible sign, e.g. 87:110,295,136,321 or Bare:180,295,227,320. Use Marked for low linked bends carrying a raised mark, Bare when no extra mark is visible. Use 36005026 for a separate short slant and 30001014 for a broad rising bowl. Count short slants after the right leg of an arch and before the continuous rising bowl. Never invent a number. For doubtful ink put ? before the nearest group or two, e.g. ?3/7:... or ?:... if none fits. Describe it explicitly after |.

A connected combination needs an enclosing box and slash-separated internal boxes, one for each visible part including each free slant. Use +4 for a low link crossing two tall shafts, +Crossed for a low link crossing a single tall returning shaft, and +13 for an arch, free slants and bowl when joined. Example with two free slants

    end - +13:160,300,263,350/160,318,190,350/194,318,208,350/211,318,226,350/228,300,263,350

If the strokes are separate, enter the components separately. Preserve two plausible segmentations in a note. Include the raised projection within the full guide. Never use an existing example as a template for positions, sign counts or where words begin. Report incomplete work as a final # comment with exact stopping place. Do not publish, commit or modify files.
