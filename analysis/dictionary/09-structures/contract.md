# Parallel study

Only write under your assigned subfolder of analysis/dictionary/09-structures. You share the workspace. Do not edit earlier files or other lanes. Read reservation.md first. Do not view held-out scans or their prior observations, including in galleries or broad reports. Use local sources only. Use independent fresh visual agents (fork_turns none) with neutral assignments, separate raw observations before comparisons. Limit concurrency to the work needed. No new top-level threads. Save files as you go, keep outputs compact and finish a bounded investigation with actual visual findings, no planning handoff. No external actions. Use original Yale TIFFs. Original unturned pixel coordinates with exclusive right and bottom. Include links, sources and checksums via index.csv. Preserve contradictory cases. No transcription evidence for sign or boundary choices. No requirement to force a result. Report how this changes a possible reading. Follow project AGENTS.md.

## Interpretation lanes
Produce report.md plus entries.tsv and sites.tsv in YOUR folder with literal tab separated headers, UTF-8 no embedded tabs or newlines. One entry per distinct observation with >=2 visually inspected examples. Make addresses unique within your folder. Use short precise descriptions. Give every site explicit context including uncertainty and whether targeted. Role is example, variant, counter, or uncertain. Use actual scan numbers. Turn is clockwise 0/90/180/270 for best local inspection. Fields:
id	title	form	function	rival	support	against	next
entry	scan	x0	y0	x1	y1	turn	role	visible	neighbours	position	illustration	caution

## Map lanes
Produce report.md, review.tsv (one row per assigned scan), edits.tsv in YOUR folder. Preserve independent raw observations. Review against current FINAL map boxes in ../08-concordance/mapping/groups.csv, using visible full-page overlays plus close looks at continuous blocks, never drafts in overlays/. Do not modify old maps. Edits replace or add boxes in a new revision. Record one row per new box. When replacing several earlier boxes list their IDs space-separated in replaces, or - for pure addition. Splits can repeat the same IDs in multiple rows. For an entirely false detection use action exclude with exact ID and its bbox. For all other edits use action draw, with 0/90/180/270 clockwise. Respect uncertainties. Headers:
scan	checked	outstanding
scan	action	replaces	x0	y0	x1	y1	turn	visible	caution
