import json, sys
src, out = sys.argv[1], sys.argv[2]
P = {p["id"]: p for p in json.load(open(src))}
AX = "https://arxiv.org/abs/"
ev = lambda title, url, note: {"title": title, "url": url, "note": note}

G = {}  # graded predictions, due by 2030
G["b22"] = dict(status="yes",
  reading="The largest reported training set went from about 25,000 hours when the essay's figures were compiled to about 800,000 hours in December 2026 (MIND-EEG, a preprint, self-reported). Ten million is another factor of 12.5 in four years. The record has grown faster than that for three years.",
  criterion="Hours of human brain recordings in the largest single training corpus reported in a paper or release, any modality, open or private. Self-reported hours count, and are marked as such.",
  changes="A year with no new record. Or a finding that the 800,000 hours are mostly sleep and clinical recordings that do not help decoding, which would make hours the wrong unit.",
  evidence=[ev("MIND-EEG: Scaling EEG Foundation Models with 800k Hours of Heterogeneous Data", AX+"2612.24072", "Preprint, 15 Dec 2026 · 353 datasets, 108M parameters"),
            ev("Universal Brain Model (Meta FAIR)", AX+"2612.34411", "Preprint, 21 Dec 2026 · 113,100 hours over five recording devices, 61,100 of them invasive"),
            ev("LaBraM at Scale", AX+"2611.03165", "Preprint, Nov 2026 · 79,910 hours of EEG")])
G["b2"] = dict(status="no",
  reading="The largest brain model reported has 1.97 billion parameters. A trillion is 500 times more. Model size has grown about 1.4 times a year since 2023, and the two newest record-setting corpora were trained with small models: 108 million and 308 million parameters. Two 2025 papers report that more parameters stop helping at today's data sizes.",
  criterion="Parameters of the largest brain foundation model with public weights, counting a language-model backbone if it is part of the release. The prediction also needs use by an independent team.",
  changes="A release above 9 billion parameters by the end of 2027. That would put the field back on the needed pace.",
  evidence=[ev("LaBraM at Scale", AX+"2611.03165", "Nov 2026 · ten models from 5.8M to 1.97B parameters"),
            ev("DIVER-1", AX+"2512.19097v3", "“expanding unique recordings and training sufficiently long are more reliable scaling axes than increasing parameter count alone”"),
            ev("Uni-NTFM", AX+"2509.24222", "Sep 2025 · gains flatten above 800M parameters on a 10,000-hour corpus (appendix)")])
G["b29"] = dict(status="none",
  reading="The best published figure for a new person is about one hour: MindEye2 (fMRI, 2024) and MEG-XL (MEG, 2026). No brain-signal system has been shown to work usefully in minutes. The one system that needs no calibration at all, Meta's wristband, reads muscle signals at the wrist, not the brain.",
  criterion="Minutes of a new user's own data needed to reach the performance the paper headlines, for a non-invasive brain signal. “Useful performance” is not defined in the essay; this page takes each paper's own headline task.",
  changes="A paper showing open-vocabulary decoding on unseen people with under ten minutes of their data.",
  evidence=[ev("MindEye2: shared-subject models enable fMRI-to-image with 1 hour of data", AX+"2403.11207", "Mar 2024 · image retrieval 57% with 1 hour, 98% with 40 sessions"),
            ev("MEG-XL", AX+"2602.02494", "Feb 2026 · “matches supervised performance with a fraction of the data (e.g. 1hr vs 50hrs)”"),
            ev("A generic non-invasive neuromotor interface (Meta, Nature 2025)", "https://doi.org/10.1038/s41586-025-09255-w", "Wrist muscle signals · works with no calibration after training on up to 6,527 people")])
G["b6"] = dict(status="none",
  reading="Nobody publishes a count of consumer brain-sensing devices. The largest public claim is Muse's “over 500,000 users”, cumulative and undated. No maker of a 2026 launch has published unit numbers. Whether wrist bands that read muscle signals count is not defined, and it could decide the answer, because Meta sells one with its display glasses.",
  criterion="Cumulative units shipped of consumer devices that sense brain activity (EEG, fNIRS, ultrasound, MEG), summed over makers' own statements. Wristbands that read muscle signals are shown separately.",
  changes="Any maker publishing unit numbers. A large launch by Apple, Meta or Samsung with brain sensors.",
  evidence=[ev("Muse (headband)", "https://en.wikipedia.org/wiki/Muse_(headband)", "Company claim of over 500,000 users, undated; flagged as promotional on the page"),
            ev("EEG devices in 2026 (Neurofounders)", "https://www.neurofounders.co/articles/eeg-devices-in-2026-headsets-headbands-earbuds", "Prices and channel counts for current devices; no unit numbers")])
G["b31"] = dict(status="no",
  reading="An independent count finds at least 138 people who have received a long-term recording implant since 1998, 69 of them since January 2024. Ten thousand needs growth of about 2.8 times a year; the count has grown about 1.3 times a year since 2023. The essay's own chart puts users at about 2,500 in 2026, so the author is probably counting a wider class of devices than this. Two Chinese makers report numbers of their own: StairMed 42 people implanted long-term by December 2026, Neuracle 36 in its trials. How many of them the count of 138 already holds is not checked.",
  criterion="People with a long-term implanted device that records brain activity for a brain-computer interface. Stimulators, cochlear implants and retinal implants are excluded. People whose implant was removed still count, which flatters the number.",
  changes="The author stating which devices he counts. A commercial approval in the US. China's approved implant (Neuracle NEO, March 2026) reaching hundreds of patients.",
  evidence=[ev("Brain implant count (IQ Metrics)", "https://iqmetrics.org/research/brain-implant-count/", "One tracker's tally, 29 Oct 2026 · at least 138, about 166 with looser reports"),
            ev("Neuralink: two years of Telepathy", "https://neuralink.com/updates/two-years-of-telepathy/", "Company statement · 21 participants in January 2026"),
            ev("StairMed: 42 long-term implants", "https://www.stairmed.com/news/wrs-01-clinical-progress", "Company statement, in Chinese · 10 Dec 2026"),
            ev("Neuracle: about the company", "https://www.neuracle.cn/gsjj", "Company statement, in Chinese · 36 trial surgeries, registered 13 March 2026")])
G["b13"] = dict(status="yes",
  reading="On a wide definition this is already met: one newsletter's count of private neurotech funding sums to about $12 billion for 2021 to 2026. On a narrow one, companies building brain-computer interfaces raised about $4.1 billion from 2024 to 2026, $2.6 billion of it in 2026. At that rate the narrow count passes $8 billion in 2028.",
  criterion="Cumulative venture funding of brain-computer interface companies, narrow definition, summed from 2024 because no earlier series was found. The chart therefore understates the total.",
  changes="Funding in 2027 below $1 billion on the narrow count.",
  evidence=[ev("The Neurotech Funding Review 2026", "https://theneurotechnewsletter.substack.com/p/the-neurotech-funding-review-2026", "Newsletter estimate, 17 Dec 2026 · all neurotech: $2.54B in 2025, $3.63B in 2026"),
            ev("Brain-computer interface funding trends (New Market Pitch)", "https://newmarketpitch.com/blogs/news/brain-computer-interface-funding-trends", "Tracker estimate · BCI only: $233M+ in 2024, $1.3B+ in 2025, $2.6B+ in 2026")])
G["b20"] = dict(status="loose",
  reading="If a wristband that reads muscle signals counts, this was met in 2025: Meta's works on new users with no calibration. For signals from the brain, decoding on people the model has never seen is above chance and no more. “Reliable” has no number attached.",
  criterion="A peer-reviewed or preprint result where a non-invasive brain-signal decoder reaches at least 80% of its within-person accuracy on people it has never seen, with no calibration data. The 80% bar is this page's, not the essay's.",
  changes="The author stating a threshold and whether muscle signals count.",
  evidence=[ev("A generic non-invasive neuromotor interface (Meta, Nature 2025)", "https://doi.org/10.1038/s41586-025-09255-w", "Wrist muscle signals · no calibration needed"),
            ev("Imagined speech on held-out subjects (MEG)", AX+"2605.08075", "May 2026 · “significantly above chance”, no accuracy figure in the abstract"),
            ev("The Brain's Bitter Lesson (Oxford)", AX+"2406.04328", "2024 · “generalisation across participants, datasets, tasks, and even to novel subjects”")])
G["b4"] = dict(status="none",
  reading="No paper or post from a frontier lab naming brain-computer interfaces as a way to align AI was found. Not searched systematically yet.",
  criterion="A paper or official blog post by OpenAI, Anthropic, Google DeepMind, Meta or xAI that presents neural data or brain-computer interfaces as a method for AI alignment or safety, not only as a product.",
  changes="Such a post.", evidence=[])
G["b12"] = dict(status="none",
  reading="No frontier lab has published this. The essay's own text and its source note disagree on what the existing research shows: the text says brain tuning improves performance, the note says it does so “without harming” it.",
  criterion="A frontier lab's paper or model card showing that training on brain recordings improves a named public benchmark for one of its flagship models, against the same model without it.",
  changes="Such a paper.", evidence=[])
G["b3"] = dict(status="none",
  reading="No frontier model's documentation lists brain recordings as training data.",
  criterion="A model card, paper or official statement from a frontier lab saying that human brain recordings were part of the training data of a released general-purpose model.",
  changes="Such a statement. A data-licensing deal between a lab and a neural data company would be the leading sign.", evidence=[])
G["b14"] = dict(status="loose",
  reading="The wording sets no performance bar, so a weak product would satisfy it. The closest candidate is Sabi's EEG beanie, announced for the end of 2026; shipping is not confirmed and its 30 words a minute is the company's claim.",
  criterion="A non-invasive device that reads brain signals, that anyone can buy, and that sends text or commands to an AI assistant with no keyboard, voice or muscle input, with an error rate measured by someone other than the maker.",
  changes="Sabi or another maker shipping, with an independent test.",
  evidence=[ev("Inside the beanie that transforms thought to text (Neurofounders)", "https://www.neurofounders.co/articles/inside-the-beanie-that-transforms-thought-to-text", "Press report · company claims; $50M seed in October 2026")])
G["b1"] = dict(status="yes",
  reading="Probably met nine months before the essay was published. OpenAI took part in the $252 million seed round of Merge Labs, announced in January 2026. OpenAI's own share is not public; in a round of that size, eight figures is the likely minimum. The author lists the prediction as open.",
  criterion="A disclosed investment of $10 million or more by OpenAI, Anthropic, Google DeepMind, Meta or xAI in a company whose main product is a brain-computer interface.",
  changes="A disclosure of OpenAI's share below $10 million. Or the author stating that this round does not count and why.",
  evidence=[ev("OpenAI backs ultrasound-based brain-computer interface startup with $252M seed round", "https://www.biopharmatrend.com/news/openai-backs-ultrasound-based-brain-computer-interface-startup-with-252m-seed-round-1470/", "Press report, January 2026 · Merge Labs; also Bain Capital and Gabe Newell")])
G["b26"] = dict(status="no",
  reading="This asks a non-invasive device to beat, within three years, the best speed any brain implant has reached, and on a harder task. The implant record is 78 words a minute (2023) for attempted speech. For inner speech, implants make errors on 26 to 54% of words. Without surgery, the best result is typed sentences read from a room-sized MEG scanner with 39% of words wrong, and imagined speech is decoded “above chance”.",
  criterion="Words per minute of open-vocabulary inner speech decoded from a non-invasive brain signal, with a word error rate under 25%, in a paper. The 25% bar is this page's, not the essay's.",
  changes="Any non-invasive result that decodes open-vocabulary imagined sentences at all. None exists yet.",
  evidence=[ev("Brain2Qwerty v2: accurate decoding of natural sentences from non-invasive brain recordings (Meta)", "https://ai.meta.com/research/publications/accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/", "June 2026 · MEG, typed sentences, 39% word error rate, 9 people with 10 hours each"),
            ev("A high-performance neuroprosthesis for speech decoding and avatar control (UCSF)", "https://doi.org/10.1038/s41586-023-06443-4", "2023 · implant, median 78 words a minute"),
            ev("Inner speech in motor cortex (Stanford)", "https://doi.org/10.1016/j.cell.2025.06.015", "2025 · implant, inner speech, 26 to 54% word error rate on a 125,000-word vocabulary")])
G["b30"] = dict(status="none",
  reading="No lab has said so publicly.",
  criterion="A statement by a frontier lab that brain recordings of people were used as a feedback or evaluation signal for a released model.",
  changes="Such a statement.", evidence=[])
G["b9"] = dict(status="met",
  reading="Met as worded, four years before the essay. The US list of critical and emerging technologies of February 2022 names “Brain-computer interfaces” under Human-Machine Interfaces. The February 2024 update widens it to “Neurotechnologies”. The author lists the prediction as open at 90%, so he may mean something stronger, such as export controls.",
  criterion="Brain-computer interfaces or neurotechnology named on the list of critical and emerging technologies published by the US National Science and Technology Council.",
  changes="The author stating which designation he means.",
  evidence=[ev("Critical and Emerging Technologies List Update, February 2022", "https://bidenwhitehouse.archives.gov/wp-content/uploads/2022/02/02-2022-Critical-and-Emerging-Technologies-List-Update.pdf", "Official document · subfield “Brain-computer interfaces”"),
            ev("Critical and Emerging Technologies List Update, February 2024", "https://bidenwhitehouse.archives.gov/wp-content/uploads/2024/02/Critical-and-Emerging-Technologies-List-2024-Update.pdf", "Official document · subfield “Neurotechnologies”")])
G["b32"] = dict(status="none",
  reading="A bill exists and has not passed: the MIND Act, introduced in the Senate in September 2025. It orders a study by the Federal Trade Commission and sets no limits itself. Four states have their own neural data laws.",
  criterion="A federal statute or binding federal rule in force that limits the collection, resale or secondary use of neural data.",
  changes="The MIND Act or a successor passing a chamber.",
  evidence=[ev("MIND Act, S.2925, bill text", "https://www.govinfo.gov/content/pkg/BILLS-119s2925is/xhtml/BILLS-119s2925is.html", "Introduced 24 Sep 2025 · current status not checked"),
            ev("Comparing new neural data privacy laws in 4 states (Cooley)", "https://cdp.cooley.com/wp-content/uploads/2025/06/Law360-Comparing-New-Neural-Data-Privacy-Laws-In-4-States.pdf", "Colorado, California, Montana, Connecticut")])

preds = []
for p in P.values():
    d = dict(p); d.pop("status", None)
    if p["id"] in G: d.update(G[p["id"]])
    else:
        assert p["byYear"] > 2030, p
        d["status"] = "later"
    preds.append(d)
assert sum(1 for p in preds if p["status"] != "later") == 16

h = lambda date, value, label, url: {"date": date, "value": value, "label": label, "url": url}
meters = [
 dict(id="m-hours", pred="b22", title="Hours of brain recordings in the largest training set", unit="hours", unit_long="Hours", conf=75,
      chart_title="Largest training corpus reported, hours (log scale)",
      target={"value": 1e7, "year": 2030}, today={"value": 798943, "date": "2026-12-15"},
      pace={"from": {"value": 6700, "date": "2023-09-01"}, "to": {"value": 798943, "date": "2026-12-15"}},
      history=[h("2023-09", 6700, "BrainLM (fMRI)", "https://www.biorxiv.org/content/10.1101/2023.09.12.557460v2"),
               h("2024-08", 25000, "NeuroLM (EEG)", AX+"2409.00101"),
               h("2024-09", 40907, "BrainWave (EEG and intracranial)", AX+"2402.10251v5"),
               h("2025-10", 61415, "REVE (EEG)", AX+"2510.21585"),
               h("2026-11", 79910, "LaBraM at Scale (EEG)", AX+"2611.03165"),
               h("2026-12-15", 798943, "MIND-EEG (EEG, self-reported)", AX+"2612.24072")]),
 dict(id="m-params", pred="b2", title="Parameters of the largest brain model", unit="parameters", unit_long="Parameters", conf=80,
      chart_title="Largest brain model reported, parameters (log scale)",
      target={"value": 1e12, "year": 2030}, today={"value": 1.97e9, "date": "2026-11-02"},
      pace={"from": {"value": 650e6, "date": "2023-09-01"}, "to": {"value": 1.97e9, "date": "2026-11-02"}},
      history=[h("2023-09", 650e6, "BrainLM", "https://www.biorxiv.org/content/10.1101/2023.09.12.557460v2"),
               h("2024-02", 1.065e9, "Brant-2", AX+"2402.10251v1"),
               h("2024-08", 1.696e9, "NeuroLM (with its language model)", AX+"2409.00101"),
               h("2025-09", 1.9e9, "Uni-NTFM", AX+"2509.24222"),
               h("2026-11-02", 1.97e9, "LaBraM Giant", AX+"2611.03165")]),
 dict(id="m-funding", pred="b13", title="Venture funding of brain-computer interface companies, cumulative", unit="$", unit_long="US dollars, cumulative since 2024", conf=90,
      chart_title="Cumulative funding since 2024, narrow definition (log scale)",
      target={"value": 8e9, "year": 2029}, today={"value": 4.133e9, "date": "2026-12-17"},
      pace={"from": {"value": 1.533e9, "date": "2025-12-31"}, "to": {"value": 4.133e9, "date": "2026-12-17"}},
      history=[h("2024-12-31", 0.233e9, "2024", "https://newmarketpitch.com/blogs/news/brain-computer-interface-funding-trends"),
               h("2025-12-31", 1.533e9, "2024 and 2025", "https://newmarketpitch.com/blogs/news/brain-computer-interface-funding-trends"),
               h("2026-12-17", 4.133e9, "2024 to 17 Dec 2026", "https://newmarketpitch.com/blogs/news/brain-computer-interface-funding-trends")]),
 dict(id="m-implants", pred="b31", title="People with a brain-recording implant", unit="people", unit_long="People", conf=80,
      chart_title="People implanted since 1998, cumulative (log scale)",
      target={"value": 10000, "year": 2030}, today={"value": 138, "date": "2026-10-29"},
      pace={"from": {"value": 67, "date": "2023-12-31"}, "to": {"value": 138, "date": "2026-10-29"}},
      history=[h("2023-12-31", 67, "Patrick-Krueger et al. 2024, as cited by IQ Metrics", "https://iqmetrics.org/research/brain-implant-count/"),
               h("2026-10-29", 138, "IQ Metrics tally", "https://iqmetrics.org/research/brain-implant-count/")]),
 dict(id="m-consumer", pred="b6", title="Consumer brain-sensing devices shipped, cumulative", unit="devices", unit_long="Devices or users", conf=75,
      chart_title="Largest single public claim, devices or users (log scale)",
      target={"value": 1e7, "year": 2030}, today={"value": 500000, "date": "2026-12-27"}, pace=None, pace_note="no series published",
      history=[h("2026-12-27", 500000, "Muse, “over 500,000 users” (company claim, undated)", "https://en.wikipedia.org/wiki/Muse_(headband)")]),
 dict(id="m-calibration", pred="b29", title="Minutes of a new user's data before it works", unit="minutes", unit_long="Minutes", conf=75, direction="down",
      chart_title="Calibration data needed for a new person, minutes (log scale)",
      target={"value": 5, "year": 2029}, today={"value": 60, "date": "2026-12-27"}, pace=None, pace_note="one step in 2024, none since",
      history=[h("2023-05", 2400, "MindEye (fMRI, up to 40 hours)", AX+"2305.18274"),
               h("2024-03", 60, "MindEye2 (fMRI, 1 hour)", AX+"2403.11207")]),
]

assumptions = [
 dict(id="a-signal", title="1. The signal outside the skull carries enough information", section="Part II, section 15", status="none", status_label="Unsettled",
      quote="Non-invasive brain signals carry enough information. The brain needs to emit enough information for a sensor outside of the skull to be able to decode it. Early results suggest they do.",
      today="The gap to implants is still large, and the signal that can be worn is the weak one. Typed sentences are read from a room-sized MEG scanner with 39% of words wrong; from EEG, the signal a wearable can record, 65% of characters are wrong against 29% for MEG (second-hand figures). An implant reached over 99% word accuracy in home use in 2026.",
      settles="A wearable sensor, not a scanner, decoding open-vocabulary sentences with under 25% of words wrong. Or a result showing where accuracy stops improving however much data is added.",
      watch="Word error rate of the best non-invasive sentence decoder: 39% (Brain2Qwerty v2, MEG, June 2026). Implant reference: under 1% to 6%.",
      against="The skull blurs the signal before it reaches the sensor, and more data cannot recover what was never recorded. A 2025 paper on implant data, where the signal is far cleaner, already concludes that scaling “seems unlikely to resolve limitations stemming from sensor variability”.",
      evidence=[ev("Brain2Qwerty v2 (Meta)", "https://ai.meta.com/research/publications/accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/", "“the performance gap with intracranial approaches could be partially bridged through data scaling”"),
                ev("Speech and cursor implant in home use (UC Davis, Nature Medicine 2026)", "https://doi.org/10.1038/s41591-026-04414-6", "Implant · over 99% word accuracy, 56 words a minute"),
                ev("NDT3", "https://www.biorxiv.org/content/10.1101/2025.02.02.634313v1", "Implant data · limits of scaling")]),
 dict(id="a-scaling", title="2. Decoding keeps improving up to 100,000 and 1,000,000 hours", section="Part II, section 15", status="none", status_label="First test: small gain",
      quote="must persist at 100K-hour and 1M-hour corpora rather than plateau early",
      today="The first test at his threshold arrived eleven weeks after the essay. MIND-EEG trained on about 800,000 hours and reports that going from 56,000 to 800,000 hours, 14 times more data, improved accuracy on unseen people by 3.5%. So there is no plateau, and the gain per tenfold of data is small. A second preprint (LaBraM at Scale) finds that the variety of sources matters more than the hours. Meta's benchmark finds that foundation models “only marginally outperform task-specific models”.",
      settles="The same model evaluated on one fixed task at 10,000, 100,000 and 1,000,000 hours by someone other than its authors. The slope per tenfold of data is the number.",
      watch="Accuracy gained on unseen people per tenfold of training data: about 3% (MIND-EEG, self-reported, one paper).",
      against="A log-linear curve never plateaus and can still be useless: if each tenfold of data buys 3 points of accuracy, closing a 40-point gap takes thirteen tenfolds. The essay's evidence (Banville et al.) stops at 498 hours and concerns images people are looking at.",
      evidence=[ev("MIND-EEG", AX+"2612.24072", "Dec 2026 · “increasing pretraining data from 56k to 800k hours improves cross-subject balanced accuracy by 3.5%”"),
                ev("LaBraM at Scale", AX+"2611.03165", "Nov 2026 · “corpus breadth outweighs raw duration”"),
                ev("NeuralBench-EEG (Meta)", AX+"2605.08495", "May 2026 · “current foundation models only marginally outperform task-specific models”"),
                ev("Scaling laws for decoding images from brain activity (Banville et al., Meta)", AX+"2501.15322", "Jan 2025 · the essay's main evidence; 84 people, 498 hours"),
                ev("The Promises and Perils of EEG pretraining", AX+"2611.37346", "Nov 2026 · gains “small or absent for motor imagery”")]),
 dict(id="a-people", title="3. Models trained on many people work on a new person in minutes", section="Part II, section 15", status="none", status_label="Not shown for brain signals",
      quote="Brain foundation models generalize across people. Models trained across enough subjects must reduce per-user calibration from hours to minutes or eliminate it entirely.",
      today="Shown for muscle signals at the wrist, after training on up to 6,527 people. Not shown for the brain: the best figure is about one hour of a new person's data. The essay's own key source found that more hours from the same person helped more than more people.",
      settles="A brain-signal decoder that reaches most of its within-person accuracy on unseen people with a few minutes of data, on a task harder than classification into a handful of classes.",
      watch="Minutes of a new user's data needed: 60 (MindEye2 and MEG-XL). His prediction: under 5 by 2029.",
      against="If more data per person beats more people, the cheapest test of assumption 2 is a few hundred paid volunteers recorded for a thousand hours each, and a consumer device is not needed for it. That cuts against the consumer-first path the essay argues for.",
      evidence=[ev("A generic non-invasive neuromotor interface (Meta, Nature 2025)", "https://doi.org/10.1038/s41586-025-09255-w", "Wrist muscle signals · zero calibration"),
                ev("MindEye2", AX+"2403.11207", "fMRI · 1 hour of a new person's data"),
                ev("Scaling laws for decoding images from brain activity (Banville et al.)", AX+"2501.15322", "More data per person drove the gains; more people added little"),
                ev("Semantic reconstruction of continuous language (Tang et al., 2023)", "https://doi.org/10.1038/s41593-023-01304-9", "Cross-subject decoders “performed substantially worse”")]),
]

data = {
 "meta": {
  "name": "United Neurotech",
  "tagline": "A manifesto published in October 2026 argues that the recipe behind modern AI, more data and bigger models, will let us read the brain without surgery before the decade ends. This page tracks its dated predictions against public numbers and says where the evidence points.",
  "essay": {"title": "Phase Lock", "author": "Saturnin Pugnet", "url": "https://phaselock.satpugnet.com/", "version": "v1.3", "date": "2026-10-23"},
  "data_as_of": "2027-01-01",
  "note": "First draft: readings are one reader's judgement and have not been checked by a second person. Independent; not affiliated with the author.",
  "scoreboard_note": "Two of the sixteen were arguably true before the essay was published. The first real deadline is the end of 2027.",
  "assumptions_lead": "The essay names them itself: if all three hold, it expects consumers to communicate with machines by thought this decade. Every dated prediction below depends on at least one.",
  "meters_lead": "Six predictions name a number and a year. “Needed per year” is the constant growth that gets from today's value to the predicted one by the deadline. “Seen per year” is the growth of the record over the period on its chart. All sources are linked in each row's detail.",
  "footer": [
    "How this page is made. The 37 predictions, their years and confidences are quoted from Appendix A of the essay. The numbers come from papers, company statements and other trackers, each linked next to its figure and marked when it is a company's own claim. Readings are written by a person or proposed by an agent and reviewed before they change.",
    "Where a prediction is worded too loosely to resolve, the page states the test it applies and says that the bar is its own.",
    "Not yet built: a daily refresh of the numbers. Feeds that work without a key: arXiv, OpenNeuro, DANDI. Not yet checked by a second source: funding, implant count, the Metaculus reading."
  ]
 },
 "clock": {
  "headline": "3.6 months",
  "headline_label": "is how often the length of task that frontier AI can complete doubles (METR, 20 Nov 2026; 95% interval 2.1 to 4.9). The essay assumed about four.",
  "rows": [
    {"label": "Weakly general AI, forecasters' median", "value": "Aug 2027", "url": "https://www.metaculus.com/questions/3479/date-weakly-general-ai-is-publicly-known/"},
    {"label": "The same forecast as the essay quotes it", "value": "mid-2028", "url": "https://phaselock.satpugnet.com/part-2"},
    {"label": "The essay's window to act", "value": "to mid-2030s", "url": "https://phaselock.satpugnet.com/part-2"},
    {"label": "Its “ChatGPT moment” for brain interfaces", "value": "about 2031", "url": "https://phaselock.satpugnet.com/part-1"}],
  "note": "The essay's argument for urgency: brain interfaces must arrive before AI moves out of reach. The Metaculus value is a third party's reading of 18 Nov 2026 and has to be read from the live page before publishing."
 },
 "assumptions": assumptions, "meters": meters, "predictions": preds
}
# Devices of the line-up and the companies named next to a prediction: kept by hand in two files beside this script.
here = __import__("os").path.dirname(__file__)
data["devices"] = json.load(open(here + "/devices.json"))
movers = json.load(open(here + "/movers.json"))
ids = {p["id"] for p in preds}
for d in data["devices"]:
    assert set(d["preds"]) <= ids, d["id"]
for p in preds:
    p["movers"] = movers.get(p["id"], [])
for m in meters:
    P_ = next(p for p in preds if p["id"] == m["pred"])
    P_["today"], P_["target"], P_["unit"] = m["today"], m["target"], m["unit"]
json.dump(data, open(out, "w"), indent=1, ensure_ascii=False)
print("ok", len(preds), "predictions,", len(meters), "meters")
