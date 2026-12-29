[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm000888-blue)](https://doi.org/10.82901/nemar.nm000888)

# fNIRS and respiratory gas subset: breath-hold and visual stimulation (DOMRIBrain)

This subset of DOMRIBrain contains raw continuous-wave fNIRS and respiratory gas recordings from 13 participants. The title refers to the full GIN study. This release excludes MRI images, cortical surfaces and MRI quality reports.

## Source

Giulia Rocco and colleagues, [DOMRIBrain](https://gin.g-node.org/giuliarocco/DOMRIBrain), GIN commit `c2d0a5bba639fbd6256981ed3a78c90f9da3e8e8`. The source dataset_description.json dedicates the data to the public domain under CC0. The CC0-1.0 text is in LICENSE.

Please cite the GIN dataset and the [associated preprint](https://doi.org/10.64898/2026.08.10.743546). The [published article](https://doi.org/10.1016/j.neuroimage.2026.122290) reports the study in NeuroImage. Both DOIs refer to the study. The GIN commit identifies the dataset.

## File layout

Each participant directory contains a `nirs/` folder with SNIRF recordings, events, channels, optodes and coordinate metadata. Its `func/` folder holds the compressed gas tables and JSON sidecars. The root participant table describes the cohort. The two derivative folders contain the template montage and optical quality report.

## Scope and timing

The 51 recordings comprise all 26 task SNIRF runs (4.8563 hours) and all 25 corresponding respiratory gas traces (5.0425 hours). The two modalities overlap in time. Each participant completed both tasks in 1 session. There are 13 breath-hold and 12 visual gas traces because the source lacks one visual trace. Resting-state acquisitions, original LabChart files and the authors’ quality reports are outside this subset. The authors excluded three participants from their fNIRS analysis for signal quality, but all 13 are included here.

- `task-breathhold` came first. After a 60 s baseline, participants held their breath after exhaling for 20 s in each of ten 60 s cycles.
- `task-visual` followed. After a 30 s baseline, ten 31.8 s blocks of a 2 Hz reversing checkerboard alternated with fixation.
- The 26 events.tsv files contain 260 blocks from the shared GIN task tables. Code 1 marks the block for the corresponding task. Use these tables to count events once because the SNIRF files contain duplicate stimulus groups.
- Each compressed physiology table in `func/` contains two numeric columns, expired CO2 and O2 in percent, sampled at 100 Hz. StartTime is relative to the first MRI volume trigger. It does not establish the offset to the optical recording.

## Optical measurements

The NIRx Borealis recorded light intensity at 14.7964 Hz (14.8 Hz rounded). The conversion preserves the samples and sampling rate. Each run has 228 channels in volts, with 785 and 830 nm measurements for each of 114 source–detector pairs. The files list 15 sources and 25 detector indices, including eight short-separation detectors in addition to the 17 described for the long channels. The intended montage uses 54 long and 8 short pairs. The 16 short-channel wavelength rows are already included in the 228 columns. Adding ShortChannelCount to NIRSChannelCount would count those rows twice and give an incorrect total of 244. The other 52 pairs exceed 45 mm separation in the SNIRF coordinates.

460 of the 5,928 channel rows are marked `bad` in `*_channels.tsv`, in 15 recordings of 8 participants: they receive less than 1 % of the median light of their recording and show no heartbeat. 450 of them belong to the 52 pairs beyond 45 mm, where little light is expected. Another 19 rows are as dark but show a heartbeat, and 39 are as dark in two recordings where the heartbeat cannot be tested; these 58 stay `good`. The signals are unchanged.

The 13 optode tables retain the source’s subject-space and template coordinates. The authors digitized one montage and projected it onto each participant’s MRI-derived scalp surface. The 13 coordinate sidecars describe that projection and give the fiducial positions. These sparse fNIRS coordinates are the result of registration. The surface meshes themselves are absent from this revision.

The fsaverage derivative in `derivatives/fnirs-montage/` places optodes on a template using probe landmarks. It contains coordinate tables and metadata. The fNIRS quality report is in `derivatives/neuralreport/report.html`.

## Privacy and scope

SNIRF measurement dates and times are fixed placeholders (1985-01-01 at midnight). The current tree excludes the original sourcedata collection, including MRI surfaces, MRI quality assets, perfusion and anatomical imaging.

## Ethics

The GIN README gives the following statement.

> The study was carried out in accordance with the Declaration of Helsinki and was approved by the Institutional Review Board of the Department of Neurosciences, Imaging, and Clinical Sciences, University “G. D’Annunzio” of Chieti-Pescara, Italy. All participants gave written informed consent.
