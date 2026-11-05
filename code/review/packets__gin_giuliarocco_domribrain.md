# Review packet: gin_giuliarocco_domribrain

- cid: :gin:giuliarocco/domribrain | family: other | census format: json:415,svg:286,:274,nii:244,nii.gz:218,tsv:158,gii:130,csv:104 | device: unknown | licence: unknown | census hours 3.73 | census participants 10
- BIDS tree: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/work/gin_giuliarocco_domribrain/bids
- converter snapshot: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/dd4a9387d6/scripts/fnirs_bids (commit dd4a9387d6)
- dataset config: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/dd4a9387d6/scripts/fnirs_bids/configs/gin_giuliarocco_domribrain.json

## Gate report
```json
{
 "id": "gin_giuliarocco_domribrain",
 "validator": {
  "rc": 0,
  "errors": 0,
  "warnings": 131,
  "codes": {
   "warning:SIDECAR_KEY_RECOMMENDED": 130,
   "warning:JSON_KEY_RECOMMENDED": 1
  },
  "schema": "1.2.7",
  "validator": null
 },
 "roundtrip": {
  "n": 26,
  "ok": 26,
  "data_exact": 26,
  "n_times_ok": 26,
  "time_equal": 26,
  "mne_ok": 26
 },
 "events": {
  "expected": 260,
  "tsv": 260,
  "src_stim_rows": 520,
  "duplicate_rows": 260,
  "placeholder_rows": 0,
  "from_source_events_tsv": 0,
  "onsets_beyond_recording": 0,
  "onset_unparsable": 0
 },
 "warnings": [],
 "privacy": {
  "n_files": 138,
  "findings": 0,
  "kinds": {},
  "tokens_checked": 0
 },
 "files": 138,
 "bytes": 563525307,
 "subjects": 13,
 "hours": 4.856,
 "verdict": "GATE_OK",
 "reasons": []
}
```
## Conversion report summary
- selected format snirf; formats seen {'snirf': 26, 'duplicates_by_fingerprint': 0, 'added_from_listing': 0, 'listing_copies': 0}; selected 26; ok 26; fail 0; subjects 13 (census measured 8); hours 4.856; subject rules {'bids': 26}
- errors: 0
- first and last recordings (of 26):
  - {"bids": "sub-01/nirs/sub-01_task-breathhold_nirs.snirf", "n_times_src": 9986, "n_times_out": 9986, "n_ch_src": 228, "data_exact": true, "time_equal": true, "events_src": 20, "events_tsv": 10, "events_from": "events_file", "fs": 14.7964, "duration_s": 674.894, "pos_dim": 3, "mne_ok": true, "edits": {"subject_id": 1, "date": 1, "dropped_tags": 1, "kept_tags": 5, "extra_nirs_blocks": 0, "renamed_block": 0}, "notes": ["events.tsv from the release's subject-level BIDS events files sub-XX/sub-XX_task-<task>_events.tsv (shared by func/, perf/ and nirs/ under the BIDS inheritance principle, release README 'Task details'); columns onset, duration, trial_type copied as released. The SNIRF stim groups of the release (two identical groups stim01 and stim1, both named '1', 10 events each) are kept in the SNIRF files as released; their onsets agree with events.tsv within one fNIRS sample (largest dif
  - {"bids": "sub-01/nirs/sub-01_task-visual_nirs.snirf", "n_times_src": 9887, "n_times_out": 9887, "n_ch_src": 228, "data_exact": true, "time_equal": true, "events_src": 20, "events_tsv": 10, "events_from": "events_file", "fs": 14.7964, "duration_s": 668.203, "pos_dim": 3, "mne_ok": true, "edits": {"subject_id": 1, "date": 1, "dropped_tags": 1, "kept_tags": 5, "extra_nirs_blocks": 0, "renamed_block": 0}, "notes": ["events.tsv from the release's subject-level BIDS events files sub-XX/sub-XX_task-<task>_events.tsv (shared by func/, perf/ and nirs/ under the BIDS inheritance principle, release README 'Task details'); columns onset, duration, trial_type copied as released. The SNIRF stim groups of the release (two identical groups stim01 and stim1, both named '1', 10 events each) are kept in the SNIRF files as released; their onsets agree with events.tsv within one fNIRS sample (largest differe
  - {"bids": "sub-02/nirs/sub-02_task-breathhold_nirs.snirf", "n_times_src": 9889, "n_times_out": 9889, "n_ch_src": 228, "data_exact": true, "time_equal": true, "events_src": 20, "events_tsv": 10, "events_from": "events_file", "fs": 14.7964, "duration_s": 668.338, "pos_dim": 3, "mne_ok": true, "edits": {"subject_id": 1, "date": 1, "dropped_tags": 1, "kept_tags": 5, "extra_nirs_blocks": 0, "renamed_block": 0}, "notes": ["events.tsv from the release's subject-level BIDS events files sub-XX/sub-XX_task-<task>_events.tsv (shared by func/, perf/ and nirs/ under the BIDS inheritance principle, release README 'Task details'); columns onset, duration, trial_type copied as released. The SNIRF stim groups of the release (two identical groups stim01 and stim1, both named '1', 10 events each) are kept in the SNIRF files as released; their onsets agree with events.tsv within one fNIRS sample (largest dif
  - {"bids": "sub-13/nirs/sub-13_task-breathhold_nirs.snirf", "n_times_src": 9823, "n_times_out": 9823, "n_ch_src": 228, "data_exact": true, "time_equal": true, "events_src": 20, "events_tsv": 10, "events_from": "events_file", "fs": 14.7964, "duration_s": 663.878, "pos_dim": 3, "mne_ok": true, "edits": {"subject_id": 1, "date": 1, "dropped_tags": 1, "kept_tags": 5, "extra_nirs_blocks": 0, "renamed_block": 0}, "notes": ["events.tsv from the release's subject-level BIDS events files sub-XX/sub-XX_task-<task>_events.tsv (shared by func/, perf/ and nirs/ under the BIDS inheritance principle, release README 'Task details'); columns onset, duration, trial_type copied as released. The SNIRF stim groups of the release (two identical groups stim01 and stim1, both named '1', 10 events each) are kept in the SNIRF files as released; their onsets agree with events.tsv within one fNIRS sample (largest dif
  - {"bids": "sub-13/nirs/sub-13_task-visual_nirs.snirf", "n_times_src": 9893, "n_times_out": 9893, "n_ch_src": 228, "data_exact": true, "time_equal": true, "events_src": 20, "events_tsv": 10, "events_from": "events_file", "fs": 14.7964, "duration_s": 668.609, "pos_dim": 3, "mne_ok": true, "edits": {"subject_id": 1, "date": 1, "dropped_tags": 1, "kept_tags": 5, "extra_nirs_blocks": 0, "renamed_block": 0}, "notes": ["events.tsv from the release's subject-level BIDS events files sub-XX/sub-XX_task-<task>_events.tsv (shared by func/, perf/ and nirs/ under the BIDS inheritance principle, release README 'Task details'); columns onset, duration, trial_type copied as released. The SNIRF stim groups of the release (two identical groups stim01 and stim1, both named '1', 10 events each) are kept in the SNIRF files as released; their onsets agree with events.tsv within one fNIRS sample (largest differe
- aggregates over recordings: {'data_exact': 26, 'time_equal': 26, 'mne_ok': 26, 'optodes_differ_from_first_run': 0, 'pos_dim_3': 26, 'events_from_events_file': 26}

## Tree (top level + first subject; tree total 138 files)
- .bidsignore
- .git
- .gitignore
- .nemar
- README
- code
- dataset_description.json
- participants.json
- participants.tsv
- sub-01
- sub-02
- sub-03
- sub-04
- sub-05
- sub-06
- sub-07
- sub-08
- sub-09
- sub-10
- sub-11
- sub-12
- sub-13
- task-breathhold_events.json
- task-visual_events.json
- sub-01/nirs/sub-01_task-visual_nirs.json

## dataset_description.json
```
{
  "Name": "Occipital fNIRS during visual checkerboard and breath-hold tasks inside MRI (Rocco et al. 2026)",
  "BIDSVersion": "1.10.0",
  "DatasetType": "raw",
  "License": "CC0-1.0",
  "Authors": [
    "Giulia Rocco",
    "Davide Di Censo",
    "Lucie Chalet",
    "Elizabeth Fear",
    "Sara Pomante",
    "Francesca Graziano",
    "Manuela Carriero",
    "Mauro Gianni Perrucci",
    "David Perpetuini",
    "Richard G. Wise",
    "Antonio M. Chiarelli"
  ],
  "ReferencesAndLinks": [
    "https://gin.g-node.org/giuliarocco/DOMRIBrain",
    "https://doi.org/10.64898/2026.08.10.743546"
  ],
  "GeneratedBy": [
    {
      "Name": "fnirs_bids converter (ieeg-discovery-agent, scripts/fnirs_bids)",
      "Version": "dd4a9387d6",
      "CodeURL": "https://github.com/bruAristimunha/ieeg-discovery-agent/tree/fnirs-bids/scripts/fnirs_bids",
      "Description": "Conversion of the public release to BIDS-NIRS for a private NEMAR copy"
    }
  ],
  "SourceDatasets": [
    {
      "URL": "https://gin.g-node.org/giuliarocco/DOMRIBrain"
    }
  ],
  "HowToAcknowledge": "Please cite the original data release and the associated paper (doi:10.64898/2026.08.10.743546)."
}

```
## participants.tsv
```
participant_id	age	sex	group
sub-01	37	M	control
sub-02	33	M	control
sub-03	34	M	control
sub-04	23	M	control
sub-05	23	M	control
sub-06	27	M	control
sub-07	24	M	control
sub-08	25	M	control
sub-09	21	F	control
sub-10	22	F	control
sub-11	21	M	control
sub-12	40	M	control
sub-13	37	M	control

```
## participants.json
```
{
  "participant_id": {
    "Description": "BIDS subject label (source code kept when it is a plain code; otherwise replaced by p### to avoid identifying names)"
  },
  "age": {
    "Description": "age of the participant",
    "Units": "years"
  },
  "sex": {
    "Description": "sex of the participant as reported by the participant",
    "Levels": {
      "M": "male",
      "F": "female"
    }
  },
  "group": {
    "Description": "experimental group the participant belonged to",
    "Levels": {
      "control": "control"
    }
  }
}

```
## README
```
# DOMRIBrain: calibrated fMRI with concurrent fNIRS and respiratory gas monitoring during visual stimulation

Private NEMAR copy of a public fNIRS data release, converted to BIDS-NIRS (BIDS 1.10, SNIRF). It is not for publication by this deposit; please obtain and cite the original release.

## Original description (repository metadata, shortened)

# DOMRIBrain Calibrated fMRI with concurrent fNIRS and respiratory gas monitoring during visual stimulation and a hypercapnic breath-hold challenge. Each participant was scanned in a single session in which BOLD (gradient-echo and spin-echo) and arterial spin labelling images were acquired [...]

## Source

- Repository: other (:gin:giuliarocco/domribrain)
- URL: https://gin.g-node.org/giuliarocco/DOMRIBrain
- Creators (repository metadata): Giulia Rocco; Davide Di Censo; Lucie Chalet; Elizabeth Fear; Sara Pomante; Francesca Graziano; Manuela Carriero; Mauro Gianni Perrucci; David Perpetuini; Richard G. Wise; Antonio M. Chiarelli
- Licence stated by the source: CC0-1.0 (https://creativecommons.org/publicdomain/zero/1.0/)
- Associated paper: doi:10.64898/2026.08.10.743546 (A comparison of continuous-wave fNIRS with quantitative fMRI-derived indices of brain function in the visual cortex) [dataset config (reviewed)]

## Contents of this copy

- Recordings converted: 26 of 26 selected (snirf files in the release); subjects: 13; total duration: 4.856 h.
- fNIRS recording files found by the census, by format: {'snirf': 26}. Only the snirf files were converted.
- Other files in the release, not converted (file type: count, from the census inventory): {'svg': 834, 'nii.gz': 511, 'nii': 501, 'gii': 390, 'csv': 312, 'html': 279, '': 186, 'mat': 78, 'xml': 78, 'log': 15, 'png': 9, 'toml': 9, 'bidsignore': 6, 'sh': 6, 'gitignore': 3, 'sqlite': 3}. They stay available from the source repository.
- Only the fNIRS part of the release is converted. Not converted: MRI (anat, func GE/SE BOLD, perf pCASL, fmap), physiological recordings (expired CO2/O2), derivatives/ (cat12, mprageise, mriqc, nirsqc channel-quality reports, siam), the release events.json files (their text is summarised under Events) and the archives master.zip / master.gin.zip (git-annex pointer stubs of the same tree, no data). A resting-state run was also acquired but is not part of the public release (release README 'Task organization'). They stay available from the source repository.
- Tasks (BIDS task labels): breathhold, visual.
- Device (census): NIRx.
- Wavelengths (census, nm): 785; 830.
- Signal type: channels.tsv type/units/status of 26 runs are those stated by the source BIDS channels.tsv (the SNIRF dataType is kept as exported by the authors).

## Participants

- participants.tsv lists the 13 converted subjects. Columns age, sex, group come from the source participants.tsv or the recording file headers (13 subjects).
- age, sex and group (all 'control') as in the release participants.tsv.
- The preprint analyses 10 participants: sub-03, sub-09 and sub-10 were excluded by the authors for insufficient fNIRS data quality (release README 'Subjects'); all 13 are included here.
- Census value, population: Healthy (source: paper (gold)).

## Conversion

- SNIRF files were copied object by object (signals, time, probe, stimuli and auxiliary groups unchanged). Only /nirs/metaDataTags was rewritten: SubjectID set to the BIDS label, MeasurementDate reduced to year-month-01 (or set to unknown when the tag held no date), and tags outside a technical allow-list (units, manufacturer, model, software version, measurement time of day) dropped.
- Subject labels: plain source codes are kept; other source codes (names, initials, dates in folder names) are replaced by p###. The source-file -> BIDS mapping is kept by the depositor and not included.
- No signal was filtered, resampled, cropped or rescaled. The conversion was checked by re-reading every output SNIRF and comparing samples, time vector and channel list with the source file (all equal), and by counting events independently in the source.
- 26 of 26 converted files open with mne.io.read_raw_snirf (MNE-Python).
- Original files are not included under sourcedata/ in this copy (they keep acquisition dates and source folder names that this copy removes); they remain available from the source repository.
- Notes from the readers: events.tsv from the release's subject-level BIDS events files sub-XX/sub-XX_task-<task>_events.tsv (shared by func/, perf/ and nirs/ under the BIDS inheritance principle, release README 'Task details'); columns onset, duration, trial_type copied as released. The SNIRF stim groups of the release (two identical groups stim01 and stim1, both named '1', 10 events each) are kept in the SNIRF files as released; their onsets agree with events.tsv within one fNIRS sample (largest difference 0.061 s at 14.796 Hz over the 26 runs).

## Data provenance

Acquisition facts that the recording files do not state, with where each value comes from. Confidence: stated (the release), paper (associated paper), device-spec (manufacturer specification of the named model), software-convention (documented export convention of the software that wrote the files), derived-from-data (a test on the data).

| Fact | Value | Source | Quote | Confidence |
|---|---|---|---|---|
| Wavelengths (nm) | 785.0, 830.0 | release SNIRF files sub-*/nirs/*_nirs.snirf /nirs/probe/wavelengths (26 files) and channels.tsv wavelength_nominal | probe/wavelengths [785. 830.] | stated |
| Sampling frequency (Hz) | 14.796401515151514 | release sidecars sub-*/nirs/*_nirs.json SamplingFrequency; SNIRF time step (median 1/dt = 14.7964 Hz in all 26 files) | "SamplingFrequency":14.796401515151514 | stated |
| Device | NIRx Borealis (MR-compatible continuous-wave fNIRS; laser sources, avalanche ... | release sidecars sub-*/nirs/*_nirs.json (Manufacturer, ManufacturersModelName, SoftwareVersions, SourceType, DetectorType) | "Manufacturer":"NIRx Medizintechnik GmbH", "ManufacturersModelName":"Borealis", "SoftwareVersions":"Aurora 2023.9.6-16-gf9c9f66d", "SourceType":"LASER", "DetectorType":"APD" | stated |
| Channel kinds | raw CW light intensity (SNIRF dataType 1, NIRSCWAMPLITUDE), one channel per s... | release SNIRF measurementList dataType (1 in all 228 entries of every file) and channels.tsv | channels.tsv: S1-D1-785.0 NIRSCWAMPLITUDE S1 D1 785 V false | stated |
| Channel layout | 15 sources and 25 detectors (17 long-channel detectors + 8 short-separation d... | release README 'Apparatus' and sidecars (NIRSSourceOptodeCount 15, NIRSDetectorOptodeCount 25, ShortChannelCount 16, NIRSChannelCount 228) | README: "15 sources and 17 detectors on an EasyCap 10-5 cap, positioned to cover the occipital lobe bilaterally, giving 54 long channels (source-detector distances 21-42 mm) plus 8 short channels (8 mm) ... channels.tsv enumerates all 114 possible pairs (228 entries, one per pair per wavelength at 785 nm and 830 nm)" | stated |

- Wavelengths (nm): paper agree
```
## sample sub-01/nirs/sub-01_task-breathhold_nirs.json
```
{
  "TaskName": "breathhold",
  "SamplingFrequency": 14.7964,
  "NIRSChannelCount": 228,
  "NIRSSourceOptodeCount": 15,
  "NIRSDetectorOptodeCount": 25,
  "RecordingDuration": 674.894,
  "RecordingType": "continuous",
  "Manufacturer": "NIRx Medizintechnik GmbH",
  "FactsProvenance": {
    "wavelengths": {
      "Value": [
        785.0,
        830.0
      ],
      "Confidence": "stated",
      "Source": "release SNIRF files sub-*/nirs/*_nirs.snirf /nirs/probe/wavelengths (26 files) and channels.tsv wavelength_nominal",
      "Quote": "probe/wavelengths [785. 830.]",
      "Note": "paper agrees: the associated preprint (Rocco G. et al. 2026, bioRxiv; DOI in dataset_description ReferencesAndLinks), Methods 2.3 fNIRS: \"The source wavelengths were 785 and 830 nm.\""
    },
    "sampling_frequency": {
      "Value": 14.796401515151514,
      "Confidence": "stated",
      "Source": "release sidecars sub-*/nirs/*_nirs.json SamplingFrequency; SNIRF time step (median 1/dt = 14.7964 Hz in all 26 files)",
      "Quote": "\"SamplingFrequency\":14.796401515151514",
      "Note": "paper: \"The sampling frequency was 14.8 Hz.\""
    },
    "device": {
      "Value": "NIRx Borealis (MR-compatible continuous-wave fNIRS; laser sources, avalanche photodiode detectors), Aurora 2023.9.6",
      "Confidence": "stated",
      "Source": "release sidecars sub-*/nirs/*_nirs.json (Manufacturer, ManufacturersModelName, SoftwareVersions, SourceType, DetectorType)",
      "Quote": "\"Manufacturer\":\"N
```
## sample sub-01/nirs/sub-01_task-breathhold_channels.tsv
```
name	type	source	detector	wavelength_nominal	units	status	short_channel
S1_D1 785	NIRSCWAMPLITUDE	S1	D1	785.0	V	good	false
S1_D2 785	NIRSCWAMPLITUDE	S1	D2	785.0	V	good	false
S1_D3 785	NIRSCWAMPLITUDE	S1	D3	785.0	V	good	false
S1_D4 785	NIRSCWAMPLITUDE	S1	D4	785.0	V	good	false
S1_D9 785	NIRSCWAMPLITUDE	S1	D9	785.0	V	good	false
S1_D10 785	NIRSCWAMPLITUDE	S1	D10	785.0	V	good	false
S1_D11 785	NIRSCWAMPLITUDE	S1	D11	785.0	V	good	false
S1_D12 785	NIRSCWAMPLITUDE	S1	D12	785.0	V	good	false
S1_D17 785	NIRSCWAMPLITUDE	S1	D17	785.0	V	good	false
S1_D18 785	NIRSCWAMPLITUDE	S1	D18	785.0	V	good	true
S2_D1 785	NIRSCWAMPLITUDE	S2	D1	785.0	V	good	false
S2_D2 785	NIRSCWAMPLITUDE	S2	D2	785.0	V	good	false
S2_D3 785	NIRSCWAMPLITUDE	S2	D3	785.0	V	good	false
S2_D19 785	NIRSCWAMPLITUDE	S2	D19	785.0	V	good	true
S3_D1 785	NIRSCWAMPLITUDE	S3	D1	785.0	V	good	false
S3_D2 785	NIRSCWAMPLITUDE	S3	D2	785.0	V	good	false
S3_D3 785	NIRSCWAMPLITUDE	S3	D3	785.0	V	good	false
S3_D4 785	NIRSCWAMPLITUDE	S3	D4	785.0	V	good	false
S3_D5 785	NIRSCWAMPLITUDE	S3	D5	785.0	V	good	false
S3_D6 785	NIRSCWAMPLITUDE	S3	D6	785.0	V	good	false
S3_D8 785	NIRSCWAMPLITUDE	S3	D8	785.0	V	good	false
S3_D11 785	NIRSCWAMPLITUDE	S3	D11	785.0	V	good	false
S3_D12 785	NIRSCWAMPLITUDE	S3	D12	785.0	V	good	false
S3_D17 785	NIRSCWAMPLITUDE	S3	D17	785.0	V	good	false
S3_D20 785	NIRSCWAMPLITUDE	S3	D20	785.0	V	good	true
S4_D1 785	NIRSCWAMPLITUDE	S4	D1	785.0	V	good	false
S4_D2 785	NIRSCWAMPLITUDE	S4	D2	785.0	V	good	false
S4_D3 785	NIRSCWAMPLITUDE	S4	D3	78
```
## sample sub-01/nirs/sub-01_task-breathhold_events.tsv
```
onset	duration	trial_type	value
65.97403733	20.0	1	1
125.9886293	20.0	1	1
186.0032213	20.0	1	1
246.0178133	20.0	1	1
306.0324053	20.0	1	1
365.9794133	20.0	1	1
425.9940053	20.0	1	1
486.0085973	20.0	1	1
546.0231893	20.0	1	1
605.9701973	20.0	1	1

```
## sample sub-01/nirs/sub-01_optodes.tsv
```
name	type	x	y	z	template_x	template_y	template_z
S1	source	-83.714556959883	-3.27804186467219	-25.6075406487977	0.2	-120.5	-25.8
S2	source	-70.1034375525339	44.1738253734596	-23.0743752345565	-53.962	-96.437	-41.638
S3	source	-91.2468911879854	25.2064977181501	2.39338650087761	-30.194	-115.984	6.847
S4	source	-80.5782750316031	35.7755058328564	-13.5445064376148	-44.617	-107.744	-17.738
S5	source	-59.5484703196501	65.4039835113945	7.26897868822883	-73.902	-75.644	-7.512
S6	source	-81.2675953893288	49.1934974451953	25.8304688513619	-56.629	-93.25	35.816
S7	source	-80.3468680118064	52.0803020488792	49.8413415550198	-57.976	-81.286	56.214
S8	source	-87.4066689402352	8.34839916818037	73.6889003221086	-0.396	-83.419	84.441
S9	source	-67.1151034759886	-50.2584562397325	-13.4184407314006	54.706	-95.7	-41.405
S10	source	-79.9069670224004	-38.6074768654831	-3.78210156713064	45.255	-107.352	-17.522
S11	source	-94.2478750116546	-24.9535546277994	10.0797047605354	30.554	-115.817	7.052
S12	source	-97.518758681008	4.98533691432497	41.277590467854	-0.226	-106.72	52.115
S13	source	-62.048855367571	-65.3531918575753	27.656419103441	74.377	-74.619	-6.956
S14	source	-82.2696492628154	-43.3422349269832	38.5441749334356	56.991	-92.653	36.518
S15	source	-81.8739114468544	-39.8423109433264	60.9306284176479	58.143	-80.514	56.992
D1	detector	-80.0953216656915	21.2869902221437	-27.5910370237978	-28.049	-114.529	-33.364
D2	detector	-80.3550395004487	47.8090532096766	2.89719551046046	-56.117	-100.316	-0.
```
## sample sub-01/nirs/sub-01_coordsystem.json
```
{
  "NIRSCoordinateSystem": "Other",
  "NIRSCoordinateUnits": "mm",
  "NIRSCoordinateSystemDescription": "Brainstorm/NIRSTORM Subject Coordinate System (SCS): origin at the midpoint between LPA and RPA, positive x-axis toward the nasion (anterior), z-axis orthogonal to the LPA-RPA-NAS plane pointing superior, y-axis completing the right-handed system. Positions coregistered to each subject's individual T1w MRI.",
  "NIRSCoordinateProcessingDescription": "surface_projection",
  "FiducialsDescription": "Optode positions digitized with Polhemus for one representative subject only, then co-registered to each individual subject's MRI-derived head surface in NIRSTORM via rigid rotation/translation followed by projection onto the subject's scalp surface.",
  "FiducialsCoordinates": {
    "NAS": [
      102.03986500000006,
      -2.461246024289557e-22,
      4.0389678347315804e-22
    ],
    "LPA": [
      0.49724961093888387,
      71.98721611236525,
      -2.401069442519891e-16
    ],
    "RPA": [
      -0.49724961093888387,
      -71.98721611236525,
      2.892886477819486e-16
    ]
  },
  "FiducialsCoordinateSystem": "Other",
  "FiducialsCoordinateUnits": "mm",
  "FiducialsCoordinateSystemDescription": "Brainstorm/NIRSTORM Subject Coordinate System (SCS): origin at the midpoint between LPA and RPA, positive x-axis toward the nasion (anterior), z-axis orthogonal to the LPA-RPA-NAS plane pointing superior, y-axis completing the right-handed system. Positions coregistered to each su
```
