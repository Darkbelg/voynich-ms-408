# Voynich Ninja discussion extracts

[Downloadable text bundle](Voynich-Ninja-2026-10.zip) · [Find in the plain text](<Voynich Ninja.txt>) · [Index by thread](index.tsv) · [Source records and checksums](sources.tsv)

This is a local selection from Alexander S. Gambarian’s [Corpus Voynichianum v1.0](https://huggingface.co/datasets/Gambarian/corpus-voynichianum) ([release notes](originals/README.md)). The [forum’s own archive](https://www.voynich.ninja/archive/index.php) ([directory snapshot](originals/forum-index.html)) is for browsing individually linked sections. The download comes from the independent corpus.

## Coverage

The collection has 3,111 text entries linked to **2,980 distinct numeric thread IDs**. An entry can include many replies or only one post. Some entries overlap. The compiler dates the main public crawl to 4 October 2026, with some later posts in October. Login-only sections and attachment files are missing. Guest views sometimes omit links. See the [coverage ledger](originals/README.md#L419), [limits](originals/README.md#L440) and [attribution](originals/README.md#L499). The first name on a discussion is not its sole author. The [licence](originals/LICENSE.md) covers the compilation. Text rights stay with the contributors.

Open the text file and use Find. Searching for the literal string `f82v` without regard to case finds it under 44 thread IDs. Mentions can include quotes and links. Thread numbers, source URLs and the compiler’s identifiers appear above each extract. The index supplies UTF-8 byte ranges from the start of each added heading to the end of its text, excluding the next heading. The released attribution header and body are preserved, including masking and original line endings.

## Selection and checks

Retrieved 20 December 2026. [Zenodo v1.0](https://doi.org/10.5281/zenodo.24031111) supplies the [JSONL text archive](originals/voynich-library-texts-jsonl.zip) and [tables, code and documentation](originals/voynich-library-tables.zip). The original text and Parquet releases duplicate one another. We kept JSONL. The [updated catalogue](originals/works.csv) and [text index](originals/texts_index.csv) are from [Hugging Face](https://huggingface.co/datasets/Gambarian/corpus-voynichianum/tree/477b4f4b0440b6c641199ab8c8b90683b59badf7) following the [9 November correction](originals/manifest.json#L4805). The original headers can still contain older attributions.

1. Select catalogue records with kind `forum` and hostname `voynich.ninja` or `www.voynich.ninja`. There are 2,995 records and 3,128 texts.
2. Check both ZIP hashes against [archives.json](originals/archives.json) and each JSONL shard and corrected CSV against [manifest.json](originals/manifest.json). For all 3,128 texts, verify SHA-256 of the UTF-8 header followed by the body against the text index.
3. Keep nonempty bodies with a numeric thread ID in the source URL. Exclude nine machine translations and eight entries without a thread path. Keep each remaining entry, including individually captured posts and partial threads. Group by numeric ID in ascending order, preserving shard and row order within an ID. The index records the source hashes. A matching hash checks fidelity to the corpus, not completeness against the live forum.

The ZIP contains the selected text, index, this guide, licence, release notes, forum directory and source register. Large original inputs stay separately in the project.
