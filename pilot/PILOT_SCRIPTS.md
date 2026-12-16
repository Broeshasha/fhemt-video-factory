# PILOT SCRIPTS (10) — for review

Arabic voice lines carry tashkeel for the SILMA voice; English beside every line is for review only.
Sources: read-only checked content in `C:\kampuslink-content\v2` (ids in each section). Art: subject colour background, white flat shapes, one amber #FFB703 accent.

| script | type | target s | est. s | tashkeel | sympy | numbers not in pack | bad ids | voice Arabic-only | cost |
|---|---|---|---|---|---|---|---|---|---|
| CH-PHY-3002-01 | chapter | 60-120 | 77 | 100.0 % | 10/10 | 0 | 0 | ok | $0.0792 |
| CH-SVT-3001-01 | chapter | 60-120 | 85 | 100.0 % | 3/3 | 0 | 0 | ok | $0.0702 |
| KEY-M-EXP-07 | key_idea | 60-90 | 70 | 100.0 % | 6/6 | 3 | 0 | ok | $0.0730 |
| KEY-P-NUC-05 | key_idea | 60-90 | 70 | 100.0 % | 10/10 | 1 | 0 | ok | $0.0658 |
| KEY-C-KIN-03 | key_idea | 60-90 | 64 | 100.0 % | 5/5 | 0 | 0 | ok | $0.0529 |
| MIST-MC-MATH-001 | mistake | 30-45 | 37 | 100.0 % | 5/5 | 0 | 0 | ok | $0.0452 |
| MIST-MC-SVT-001 | mistake | 30-45 | 31 | 100.0 % | 0/0 | 0 | 0 | ok | $0.0433 |
| MKT-BAC30-2021-S2-E2-Q3 | marketing_bac | 15-45 | 38 | 100.0 % | 5/5 | 0 | 0 | ok | $0.0462 |
| MKT-MISTAKE-MC-PHY-016 | marketing_mistake | 15-45 | 33 | 100.0 % | 3/3 | 0 | 0 | ok | $0.0434 |

**Failed requests:** CH-MATH-3004-02: stop_reason max_tokens

## CH-PHY-3002-01 — Nuclear transformations in two minutes

**التحولات النووية في دقيقتين**

- Type: **chapter** · subject phy · ids: `{"module": "3002", "batch": "phy_ch01", "example_skill": "P-NUC-04"}`
- Target length: 60-120 s · estimated from voice: **77 s** (176 Arabic words at 2.3 w/s) · scene timings add up to 101 s
- Tashkeel on voice lines: 100.0 % of words · voice lines Arabic-only: yes
- Cost of this script (batch): $0.0792 · tokens in 6369 + cache read 0 + cache write 6770, out 11852

**HOOK (first 3 s)** — Nuclear transformations in one short video

| # | s | on screen (visual) | voice ar | voice en | caption ar / en |
|---|---|---|---|---|---|
| hook | 3 | Physics base #5B3FA0 background. A white circle (the nucleus) with a few soft #CBBDF0 dots inside. One amber #FFB703 dot pops out of the nucleus and flies away.<br>**`دراسة تحولات نووية`** | <div dir="rtl">هَلْ نَفْهَمُ التَّحَوُّلَاتِ النَّوَوِيَّةَ فِي فِيدْيُو قَصِيرٍ؟</div> | Can we understand nuclear transformations in one short video? | <div dir="rtl">التحولات النووية في فيديو قصير</div>Nuclear transformations in one short video |
| scene 1 | 9 | Large white nucleus drawn as a cluster of circles; protons in white, neutrons in soft #CBBDF0. Below it the symbol A over Z next to X in white. The amber accent sits on the N = A − Z line. Two nuclei side by side with the same Z and different A are shown as isotopes.<br>**`ᴬ_Z X ، N = A − Z`** | <div dir="rtl">لِلنَّوَاةِ بُرُوتُونَاتٌ وَنِيتْرُونَاتٌ، وَمَجْمُوعُهَا هُوَ النُّوَيَّاتُ. النَّظَائِرُ لَهَا نَفْسُ عَدَدِ الْبُرُوتُونَاتِ، وَعَدَدُ نُوَيَّاتِهَا مُخْتَلِفٌ.</div> | A nucleus has protons and neutrons, and together they are the nucleons. Isotopes have the same number of protons, and their number of nucleons is different. | <div dir="rtl">النظائر: نفس Z، و A مختلف</div>Isotopes: same Z, different A |
| scene 2 | 13 | A simple (N,Z) chart drawn with white axes and soft #CBBDF0 dots along the line N = Z. Three short arrows leave the stable band: one labelled β−, one β+, one α. The amber accent sits on the line showing A and Z conserved on both sides of an equation.<br>**`α ، β− ، β+ ، γ — A و Z محفوظان`** | <div dir="rtl">النَّوَى الثَّقِيلَةُ جِدًّا تُصْدِرُ أَلْفَا. زِيَادَةُ النِّيتْرُونَاتِ تُعْطِي بِيتَا نَاقِصًا، وَزِيَادَةُ الْبُرُوتُونَاتِ تُعْطِي بِيتَا زَائِدًا. فِي كُلِّ مُعَادَلَةٍ يَنْحَفِظُ مَجْمُوعُ عَدَدِ النُّوَيَّاتِ وَمَجْمُوعُ عَدَدِ الْبُرُوتُونَاتِ.</div> | Very heavy nuclei emit alpha. Extra neutrons give beta minus, and extra protons give beta plus. In every equation the total number of nucleons and the total number of protons are conserved. | <div dir="rtl">في كل معادلة: A و Z محفوظان</div>In every equation: A and Z are conserved |
| scene 3 | 11 | White decreasing exponential curve on soft-line axes. A dark #3A2869 filled zone under the curve. A soft tangent line at t = 0 meets the time axis at a point marked with an amber #FFB703 dot. Next to it a small half-sized bar marking half-life.<br>**`N(t) = N₀e^{−λt} ، t½ = ln2/λ`** | <div dir="rtl">التَّفَكُّكُ تِلْقَائِيٌّ وَعَشْوَائِيٌّ. لِعَدَدٍ كَبِيرٍ مِنَ الْأَنْوِيَةِ، يَتَنَاقَصُ الْعَدَدُ أُسِّيًّا. وَزَمَنُ نِصْفِ الْعُمْرِ هُوَ الزَّمَنُ الَّذِي يَتَفَكَّكُ خِلَالَهُ نِصْفُ الْأَنْوِيَةِ.</div> | Decay is spontaneous and random. For a large number of nuclei, the number decreases exponentially. The half-life is the time in which half of the nuclei decay. | <div dir="rtl">زمن نصف العمر: يتفكك نصف الأنوية</div>Half-life: half of the nuclei decay |
| scene 4 | 9 | A white Geiger-style tick row (short vertical white strokes per second) on a soft line; next to it a falling straight line graph of ln A against t in white. The amber accent sits on the slope of the line.<br>**`A = λN ، t = (1/λ) ln(N₀/N)`** | <div dir="rtl">النَّشَاطُ هُوَ عَدَدُ التَّفَكُّكَاتِ فِي الثَّانِيَةِ، وَيُقَاسُ بِالْبِكْرِيلِ. وَمِنْ قَانُونِ التَّنَاقُصِ نَحْسُبُ الْمُدَدَ وَنُؤَرِّخُ.</div> | Activity is the number of decays per second, measured in becquerel. From the decay law we calculate durations and do dating. | <div dir="rtl">النشاط: تفككات في الثانية</div>Activity: decays per second |
| scene 5 | 12 | Left: a white nucleus next to a loose set of separate nucleons (soft circles), the loose set drawn slightly larger. Right: a white Aston-style curve with a peak; the amber #FFB703 dot sits at the peak near A about 56 (iron).<br>**`E_ℓ = Δm c² ، E_ℓ/A`** | <div dir="rtl">كُتْلَةُ النَّوَاةِ أَصْغَرُ مِنْ مَجْمُوعِ كُتَلِ نُوَيَّاتِهَا، وَهَذَا النَّقْصُ يُعْطِي طَاقَةَ الرَّبْطِ. نُقَارِنُ الِاسْتِقْرَارَ بِطَاقَةِ الرَّبْطِ لِكُلِّ نُوَيَّةٍ، وَأَكْبَرُهَا قُرْبَ الْحَدِيدِ.</div> | The mass of a nucleus is smaller than the sum of the masses of its nucleons, and this deficit gives the binding energy. We compare stability by binding energy per nucleon, and it is largest near iron. | <div dir="rtl">نقارن الاستقرار بـ E_ℓ/A</div>Compare stability with E_ℓ/A |
| scene 6 | 11 | Two flat panels. Left: a white heavy nucleus hit by a small neutron, splitting into two smaller white circles plus soft neutrons. Right: two small white nuclei joining into one, with a small sun shape in soft tone. The amber #FFB703 accent sits on the released-energy label between them.<br>**`E_lib = Δm c²`** | <div dir="rtl">فِي الِانْشِطَارِ تَنْقَسِمُ نَوَاةٌ ثَقِيلَةٌ إِلَى نَوَاتَيْنِ أَخَفَّ. وَفِي الِانْدِمَاجِ تَتَّحِدُ نَوَاتَانِ خَفِيفَتَانِ، كَمَا فِي الشَّمْسِ. وَالطَّاقَةُ الْمُحَرَّرَةُ تُحْسَبُ مِنَ النَّقْصِ الْكُتْلِيِّ.</div> | In fission, a heavy nucleus splits into two lighter nuclei. In fusion, two light nuclei join, as in the Sun. The released energy is calculated from the mass deficit. | <div dir="rtl">انشطار واندماج: طاقة محررة</div>Fission and fusion: released energy |
| scene 7 | 9 | Clean card on the physics base: the given value of lambda written large in white. Below, the step tau = 1/lambda appearing line by line in white. The amber #FFB703 accent sits on the result 500 s.<br>**`λ = 2 × 10⁻³ s⁻¹ ⟹ τ = 1/λ = 500 s`** | <div dir="rtl">مِثَالٌ: لَامْدَا يُسَاوِي اثْنَيْنِ ضَرْبَ عَشَرَةٍ أُسْ سَالِبِ ثَلَاثَةٍ. ثَابِتُ الزَّمَنِ يُسَاوِي وَاحِدًا عَلَى لَامْدَا، أَيْ خَمْسَمِائَةِ ثَانِيَةٍ.</div> | Example: lambda equals two times ten to the minus three. The time constant equals one over lambda, that is five hundred seconds. | <div dir="rtl">τ = 1/λ = 500 s</div>τ = 1/λ = 500 s |
| scene 8 | 7 | The decaying exponential curve in white, a vertical soft line at t = τ meeting the curve; the amber #FFB703 dot sits on the curve at that point, with the label 37 % on the vertical axis.<br>**`N(τ)/N₀ = e^{−1} ≈ 0,37`** | <div dir="rtl">وَعِنْدَ هَذِهِ اللَّحْظَةِ يَبْقَى سَبْعَةٌ وَثَلَاثُونَ بِالْمِائَةِ مِنَ الْأَنْوِيَةِ.</div> | At this moment, thirty-seven percent of the nuclei remain. | <div dir="rtl">يبقى 37 %</div>37 % remains |
| scene 9 | 11 | A big white number 57 centred on the physics base, a thin soft line below it with 2008 on the left and 2026 on the right. The amber #FFB703 accent sits on the number 57. No other decoration.<br>**`57 · 2008–2026`** | <div dir="rtl">فِي فِهْرِسِنَا لِأَوْرَاقِ الْبَاكَالُورِيَا الْحَقِيقِيَّةِ، سَبْعَةٌ وَخَمْسُونَ سُؤَالًا مُنَقَّطًا يَسْتَعْمِلُ قَانُونَ التَّنَاقُصِ، بَيْنَ أَلْفَيْنِ وَثَمَانِيَةٍ وَأَلْفَيْنِ وَسِتَّةٍ وَعِشْرِينَ.</div> | In our index of real bac papers, there are fifty-seven scored questions that use the decay law, between 2008 and 2026. | <div dir="rtl">57 سؤالا منقطا، 2008-2026</div>57 scored questions, 2008-2026 |
| end card | 6 | Physics base background. The word Fhemt in large white letters in the centre; the amber #FFB703 accent is a small underline under the word.<br>**`Fhemt`** | <div dir="rtl">تَذَكَّرُوا الْفِكْرَةَ، وَتَدَرَّبُوا خُطْوَةً خُطْوَةً فِي تَطْبِيقِ فْهِمْتْ.</div> | Remember the idea, and practise step by step in the Fhemt app. | <div dir="rtl">تدربوا في فهمت</div>Practise in Fhemt |

**End card:** Fhemt — Remember the idea, and practise step by step in the Fhemt app.

**Sources:** `out/3002/chapter_01/source.json#chapter.title`, `brain/phy_ch01.json#skill_cards/P-NUC-01`, `brain/phy_ch01.json#skill_cards/P-NUC-02`, `brain/phy_ch01.json#skill_cards/P-NUC-03`, `brain/phy_ch01.json#skill_cards/P-NUC-04`, `brain/phy_ch01.json#skill_cards/P-NUC-05`, `brain/phy_ch01.json#skill_cards/P-NUC-06`, `brain/phy_ch01.json#skill_cards/P-NUC-07`, `brain/phy_ch01.json#skill_cards/P-NUC-08`, `brain/phy_ch01.json#skill_cards/P-NUC-09`, `brain/phy_ch01.json#skill_cards/P-NUC-10`, `brain/phy_ch01.json#skill_cards/P-NUC-11`, `brain/phy/bac_steps.json#3002/count/P-NUC-04`

**Sympy check: ALL PASS** (10/10)
- PASS · Neutron number N = A − Z: protons plus neutrons give A · `Z + (A - Z)` = `A` · exact (|diff| = 0)
- PASS · Decay law with tau = 1/lambda: at t = tau the fraction left is e^-1 · `exp(-lam*(1/lam))` = `exp(-1)` · exact (|diff| = 0)
- PASS · Worked example: tau = 1/lambda with lambda = 2e-3 gives 500 · `1/(2*Rational(1,1000))` = `500` · exact (|diff| = 0)
- PASS · e^-1 is about 0.37 (37 % remains) · `exp(-1)` = `0.37` · tolerance 0.005 (|diff| = 0.00212)
- PASS · Half-life t_half = ln2/lambda equals ln2 times tau · `log(2)/lam` = `log(2)*(1/lam)` · exact (|diff| = 0)
- PASS · ln 2 is about 0.693 (t_half = 0.693 tau) · `log(2)` = `0.693` · tolerance 0.001 (|diff| = 0.000147)
- PASS · After n half-lives, N0 e^(-lambda n t_half) equals N0 / 2^n · `N0*exp(-lam*n*(log(2)/lam))` = `N0/2**n` · exact (|diff| = 0)
- PASS · Activity A = -dN/dt = lambda N for N = N0 e^(-lambda t) · `-diff(N0*exp(-lam*t), t)` = `lam*N0*exp(-lam*t)` · exact (|diff| = 0)
- PASS · ln A = -lambda t + ln A0 is a line of slope -lambda · `diff(log(A0*exp(-lam*t)), t)` = `-lam` · exact (|diff| = 0)
- PASS · Dating: t = (1/lambda) ln(N0/N) recovers t from N = N0 e^(-lambda t) · `log(N0/(N0*exp(-lam*t)))/lam` = `t` · exact (|diff| = 0)

**Writer could not source (left out):** Spoken Arabic name of the unit becquerel (بِكْرِيل) is not in the pronunciation table; needs native check.; The Greek letter tau is spoken as 'ثَابِتُ الزَّمَنِ' (time constant) to avoid the uncertain reading in the pronunciation table.; The letters Z, A, N are not spoken aloud (no pronunciation entry for Z); they appear only on screen.; Exact timings of the scenes are estimates from the speaking rate, not from the pack.; The statement that the video is short or about two minutes is only a format choice, not a fact from the pack.; No count is given for how many students find this chapter hard: the pack has no such data.

---

## CH-SVT-3001-01 — Protein synthesis in 2 minutes

**تركيب البروتين في دقيقتين**

- Type: **chapter** · subject svt · ids: `{"module": "3001", "batch": "svt_se01", "example_skill": "S-PROT-02"}`
- Target length: 60-120 s · estimated from voice: **85 s** (195 Arabic words at 2.3 w/s) · scene timings add up to 108 s
- Tashkeel on voice lines: 100.0 % of words · voice lines Arabic-only: yes
- Cost of this script (batch): $0.0702 · tokens in 5834 + cache read 0 + cache write 6770, out 10169

**HOOK (first 3 s)** — How does a gene become a protein?

| # | s | on screen (visual) | voice ar | voice en | caption ar / en |
|---|---|---|---|---|---|
| hook | 3 | Background Maths-style dark app screen in SVT base #1E7A5C. A white flat outline of a cell nucleus on the left and a white ribosome-like dot cluster on the right, joined by a soft #B4E6D2 dotted line. One amber #FFB703 question mark sits on the dotted line between them.<br>**`ADN ← ؟ ← بروتين`** | <div dir="rtl">كَيْفَ تَتَحَوَّلُ المُورِثَةُ إِلَى بُرُوتِينٍ؟</div> | How does a gene turn into a protein? | <div dir="rtl">كيف تتحول المورثة إلى بروتين؟</div>How does a gene become a protein? |
| scene 1 | 10 | SVT green base #1E7A5C. White flat cell: a dark-green (#124D3A) nucleus containing a white DNA double line, and the cytoplasm around it. A short soft-tone (#B4E6D2) strand leaves the nucleus toward the cytoplasm; the amber #FFB703 accent is on this leaving strand labelled mRNA.<br>**`ADN (نواة) → ARNm → بروتين (هيولى)`** | <div dir="rtl">يُصْنَعُ البُرُوتِينُ فِي الهَيُولَى، وَيَبْقَى الحِمْضُ النَّوَوِيُّ فِي النَّوَاةِ. نُسْخَةٌ وَسِيطَةٌ تَنْقُلُ المَعْلُومَةَ: الحِمْضُ الرِّيبِيُّ الرَّسُولُ.</div> | The protein is made in the cytoplasm, and DNA stays in the nucleus. An intermediate copy carries the information: messenger RNA. | <div dir="rtl">البروتين يُصنع في الهيولى</div>Proteins are made in the cytoplasm |
| scene 2 | 10 | SVT green base. Inside the dark-green nucleus, a white DNA double line opens like a zipper; a white enzyme blob (RNA polymerase) sits on it. One strand is drawn in white and a new soft-tone strand forms against it; the amber #FFB703 accent marks the single copied (transcribed) strand.<br>**`الاستنساخ: A-U ، T-A ، C-G ، G-C`** | <div dir="rtl">فِي النَّوَاةِ، يَفْتَحُ أَنْزِيمُ بُولِيمِرَازِ الحِمْضِ الرِّيبِيِّ الحِمْضَ النَّوَوِيَّ، وَيَنْسَخُ سِلْسِلَةً وَاحِدَةً بِالتَّكَامُلِ. هَذِهِ هِيَ السِّلْسِلَةُ النَّاسِخَةُ.</div> | In the nucleus, RNA polymerase opens DNA and copies one strand by pairing. This is the transcribed strand. | <div dir="rtl">الاستنساخ: سلسلة واحدة بالتكامل</div>Transcription: one strand, by pairing |
| scene 3 | 16 | SVT green base. Two rows of white codon blocks: top row TAC GGA TTC (transcribed strand), bottom row (soft #B4E6D2) AUG CCU AAG appearing one block at a time with arrows between pairs. Amber #FFB703 accent on the first result block AUG.<br>**`TAC GGA TTC → AUG CCU AAG  (لا T في الـ ARN)`** | <div dir="rtl">لِنُجَرِّبْ: السِّلْسِلَةُ النَّاسِخَةُ هِيَ: تِي أَ سِي، جِي جِي أَ، تِي تِي سِي. نُكَمِّلُ كُلَّ قَاعِدَةٍ، فَنَحْصُلُ عَلَى: أَ يُو جِي، سِي سِي يُو، أَ أَ جِي. وَتَذَكَّرُوا: لَا تِي فِي الحِمْضِ الرِّيبِيِّ أَبَدًا.</div> | Let's try: the transcribed strand is T A C, G G A, T T C. We pair each base and get A U G, C C U, A A G. And remember: never a T in RNA. | <div dir="rtl">TAC GGA TTC ← AUG CCU AAG</div>TAC GGA TTC → AUG CCU AAG |
| scene 4 | 15 | SVT green base. A white three-block codon (three small squares) with the label 4³ = 64 next to it. A split bar: a large soft-tone (#B4E6D2) part for 61 codons → 20 amino acids, and a small dark (#124D3A) part for 3 stop codons. Amber #FFB703 accent on the AUG codon block marked start.<br>**`4³ = 64 = 61 + 3  \|  AUG = بداية`** | <div dir="rtl">الرَّامِزَةُ ثَلَاثُ قَوَاعِدَ، فَعَدَدُ الرَّامِزَاتِ: أَرْبَعَةٌ أُسْ ثَلَاثَةٍ يُسَاوِي أَرْبَعَةً وَسِتِّينَ. وَاحِدَةٌ وَسِتُّونَ رَامِزَةً تُشَفِّرُ لِعِشْرِينَ حِمْضًا أَمِينِيًّا، وَثَلَاثُ رَامِزَاتٍ لِلتَّوَقُّفِ. وَأَ يُو جِي هِيَ البِدَايَةُ.</div> | A codon is three bases, so the number of codons is four to the power three, equals sixty-four. Sixty-one codons code for twenty amino acids, and three codons are stops. And A U G is the start. | <div dir="rtl">الرامزة = ثلاث قواعد</div>A codon = three bases |
| scene 5 | 14 | SVT green base. A white ribosome made of two flat shapes (small subunit under, large subunit on top) sitting on a soft-tone mRNA line. A white tRNA shape holding a small circle (amino acid) pairs with a codon through its anticodon. A chain of circles grows with small links; amber #FFB703 accent on the peptide bond between the last two circles.<br>**`بداية ← استطالة ← نهاية (رامزة توقف)`** | <div dir="rtl">يَحْمِلُ الحِمْضُ الرِّيبِيُّ النَّاقِلُ حِمْضًا أَمِينِيًّا، وَيَتَعَرَّفُ عَلَى الرَّامِزَةِ بِرَامِزَتِهِ المُضَادَّةِ. وَيَقْرَأُ الرِّيبُوزُومُ الرِّسَالَةَ: بِدَايَةٌ، ثُمَّ اسْتِطَالَةٌ بِرَوَابِطَ بِبْتِيدِيَّةٍ، ثُمَّ نِهَايَةٌ عِنْدَ رَامِزَةِ تَوَقُّفٍ.</div> | tRNA carries an amino acid and recognises the codon with its complementary anticodon. The ribosome reads the message: initiation, then elongation with peptide bonds, then termination at a stop codon. | <div dir="rtl">الترجمة: بداية، استطالة، نهاية</div>Translation: start, elongate, stop |
| scene 6 | 20 | SVT green base. Left: a white row of three boxes DNA → mRNA → amino acids with small arrows. Right: two white curves of labelled uracil and labelled amino acids over time, soft-tone axes. Amber #FFB703 accent on the formula bracket (عدد القواعد − 6) ÷ 3.<br>**`(عدد القواعد − 6) ÷ 3`** | <div dir="rtl">فِي التَّمَارِينِ، نَنْتَقِلُ مِنَ الحِمْضِ النَّوَوِيِّ إِلَى الرَّسُولِ، ثُمَّ إِلَى الأَحْمَاضِ الأَمِينِيَّةِ بِجَدْوَلِ الشَّفْرَةِ. عَدَدُ الأَحْمَاضِ فِي البُرُوتِينِ الوَظِيفِيِّ: عَدَدُ القَوَاعِدِ نَاقِصُ سِتَّةٍ، عَلَى ثَلَاثَةٍ. وَفِي التَّجَارِبِ، اليُورَاسِيلُ المُشِعُّ يَقِيسُ الاسْتِنْسَاخَ، وَالأَحْمَاضُ الأَمِينِيَّةُ المُشِعَّةُ تَقِيسُ التَّرْجَمَةَ.</div> | In exercises we go from DNA to mRNA, then to amino acids with the code table. The number of amino acids in the functional protein is: number of bases minus six, over three. In experiments, labelled uracil measures transcription, and labelled amino acids measure translation. | <div dir="rtl">من المورثة إلى البروتين</div>From gene to protein |
| scene 7 | 16 | SVT green base. A white flat calendar-like bar from 2008 to 2025 in soft tone with small white ticks; a big white number 30 on the left. A small white paper icon labelled 2017 (جوان) on the right. Amber #FFB703 accent on the number 30.<br>**`30 سؤالاً منقطاً — أدوات الترجمة (2008–2025)`** | <div dir="rtl">فِي فِهْرِسِنَا لِامْتِحَانَاتِ البَاكَالُورْيَا الحَقِيقِيَّةِ، ثَلَاثُونَ سُؤَالًا مُنَقَّطًا يَخُصُّ أَدَوَاتِ التَّرْجَمَةِ، مِنْ سَنَةِ أَلْفَيْنِ وَثَمَانِيَةٍ إِلَى أَلْفَيْنِ وَخَمْسَةٍ وَعِشْرِينَ. وَفِي جُوَان أَلْفَيْنِ وَسَبْعَةَ عَشَرَ، طُلِبَ ذِكْرُ عَنَاصِرِ مَرْحَلَتَيِ الاسْتِنْسَاخِ وَالتَّرْجَمَةِ.</div> | In our index of real bac papers, thirty scored questions are about the translation tools, from 2008 to 2025. And in June 2017, the question asked for the elements of the transcription and translation stages. | <div dir="rtl">30 سؤالاً منقطاً في فهرسنا</div>30 scored questions in our index |
| end card | 4 | SVT green base #1E7A5C, centred white word Fhemt; soft-tone line under it. Amber #FFB703 accent on a small check mark after the word.<br>**`Fhemt`** | <div dir="rtl">وَالآنَ جَرِّبُوا ثَلَاثَةَ أَسْئِلَةٍ فِي تَطْبِيقِ فْهِمْتْ.</div> | Now try three questions in the Fhemt app. | <div dir="rtl">جرّبوا 3 أسئلة في فهمت</div>Try 3 questions in Fhemt |

**End card:** Fhemt — Now try three questions in the Fhemt app.

**Sources:** `out/3001/chapter_01/source.json#chapter.title`, `brain/svt_se01.json#skill_cards/S-PROT-01`, `brain/svt_se01.json#skill_cards/S-PROT-02`, `brain/svt_se01.json#skill_cards/S-PROT-03`, `brain/svt_se01.json#skill_cards/S-PROT-04`, `brain/svt_se01.json#skill_cards/S-PROT-05`, `brain/svt_se01.json#skill_cards/S-PROT-06`, `brain/svt_se01.json#skill_cards/S-PROT-07`, `brain/svt/bac_steps.json#3001/count/S-PROT-04`, `out/3001/chapter_01/practice.json#p_02`

**Sympy check: ALL PASS** (3/3)
- PASS · Number of possible codons: 4 to the power 3 equals 64 · `4**3` = `64` · exact (|diff| = 0)
- PASS · 61 coding codons plus 3 stop codons equals 64 · `61 + 3` = `64` · exact (|diff| = 0)
- PASS · Amino acids in functional protein = (number of bases - 6) / 3 · `(N - 6)/3` = `N/3 - 2` · exact (|diff| = 0)

**Writer could not source (left out):** The French-style readings of the base letters A, U, T, C, G in voice_ar (أَ، يُو، تِي، سِي، جِي) follow the pronunciation table, but U (يُو) is not in the table and needs native check.; Polysome, ATP/activation, and folding of the polypeptide are in the pack but left out of this video for time.; The sentence about June 2017 only says what the pack states (elements of the two stages); the marking scheme was not mentioned.

---

## KEY-M-EXP-07 — Derivative of e^{u}: don't forget u′

**مشتقة e^{u}: لا تنسوا u′**

- Type: **key_idea** · subject math · ids: `{"module": "3004", "batch": "math_ch02", "skill": "M-EXP-07"}`
- Target length: 60-90 s · estimated from voice: **70 s** (161 Arabic words at 2.3 w/s) · scene timings add up to 76 s
- Tashkeel on voice lines: 100.0 % of words · voice lines Arabic-only: yes
- Cost of this script (batch): $0.0730 · tokens in 3230 + cache read 0 + cache write 6770, out 11244

**HOOK (first 3 s)** — Is its derivative itself?

| # | s | on screen (visual) | voice ar | voice en | caption ar / en |
|---|---|---|---|---|---|
| hook | 3 | Maths base #2F4FA8 background. Large white text '(e^{−x})′ = e^{−x} ؟' with a white question mark. The amber #FFB703 accent sits on the minus sign inside the exponent.<br>**`(e^{−x})′ = e^{−x} ؟`** | <div dir="rtl">هَلْ مُشْتَقَّةُ أُسِّيَّةِ نَاقِصِ إِكْس هِيَ نَفْسُهَا؟</div> | Is the derivative of the exponential of minus x the same function? | <div dir="rtl">هل مشتقتها هي نفسها؟</div>Is its derivative itself? |
| scene 1 | 6 | Flat white formula centred on the blue background. The soft tone #AFC0EE underlines the exponent u. The amber accent sits on the factor u′ in front of the exponential.<br>**`(e^{u})′ = u′e^{u}`** | <div dir="rtl">الْقَاعِدَةُ: مُشْتَقَّةُ إِ أُسْ يُو تُسَاوِي يُو بْرِيم فِي إِ أُسْ يُو.</div> | The rule: the derivative of e to the u equals u prime times e to the u. | <div dir="rtl">(e^u)′ = u′e^u</div>(e^u)′ = u′e^u |
| scene 2 | 7 | The product rule written in white, with u′v and uv′ in two dark #1E3275 boxes separated by a soft-tone plus sign. The amber accent sits on the plus sign between the two terms.<br>**`(uv)′ = u′v + uv′`** | <div dir="rtl">وَفِي الْجُدَاءِ مُشْتَقَّةُ يُو فِي تُسَاوِي يُو بْرِيم ضَرْبُ فِي، زَائِد يُو ضَرْبُ فِي بْرِيم.</div> | For a product, the derivative of u v equals u prime times v, plus u times v prime. | <div dir="rtl">مشتقة الجداء</div>Product rule |
| scene 3 | 6 | The function f(x) = xe^{−x} appears in white. A soft-tone label 'مثال' sits in the corner. The amber accent sits on the exponent −x.<br>**`f(x) = xe^{−x}`** | <div dir="rtl">لِنَحْسُبْ مُشْتَقَّةَ الدَّالَّةِ إِفْ إِكْس تُسَاوِي إِكْس فِي إِ أُسْ نَاقِصِ إِكْس.</div> | Let's compute the derivative of the function f of x equals x times e to the minus x. | <div dir="rtl">مثال: f(x) = xe^{−x}</div>Example: f(x) = xe^{−x} |
| scene 4 | 5.5 | Step 1 in white: (e^{−x})′ = −e^{−x}. The soft tone shows the small step u = −x, u′ = −1 beside it. The amber accent sits on the minus sign in front of the result.<br>**`(e^{−x})′ = −e^{−x}`** | <div dir="rtl">أَوَّلًا: مُشْتَقَّةُ إِ أُسْ نَاقِصِ إِكْس تُسَاوِي نَاقِصَ إِ أُسْ نَاقِصِ إِكْس.</div> | First: the derivative of e to the minus x equals minus e to the minus x. | <div dir="rtl">أولا: (e^{−x})′ = −e^{−x}</div>First: (e^{−x})′ = −e^{−x} |
| scene 5 | 6 | Step 2 in white: f′(x) = 1 × e^{−x} + ... The first term is in a dark box. The amber accent sits on the number 1, the derivative of x.<br>**`f′(x) = 1 × e^{−x} + …`** | <div dir="rtl">ثُمَّ نُطَبِّقُ قَاعِدَةَ الْجُدَاءِ: إِفْ بْرِيم إِكْس يُسَاوِي وَاحِدًا فِي إِ أُسْ نَاقِصِ إِكْس،</div> | Then we apply the product rule: f prime of x equals one times e to the minus x, | <div dir="rtl">قاعدة الجداء</div>Apply the product rule |
| scene 6 | 4 | The second term appears after the first: x × (−e^{−x}) in a second dark box. The amber accent sits on the minus sign.<br>**`f′(x) = 1 × e^{−x} + x × (−e^{−x})`** | <div dir="rtl">زَائِد إِكْس فِي نَاقِصِ إِ أُسْ نَاقِصِ إِكْس.</div> | plus x times minus e to the minus x. | <div dir="rtl">+ x × (−e^{−x})</div>+ x × (−e^{−x}) |
| scene 7 | 7 | The two terms slide together and e^{−x} is pulled out in front, in white. The result (1 − x)e^{−x} appears. The amber accent sits on the factor (1 − x).<br>**`f′(x) = (1 − x)e^{−x}`** | <div dir="rtl">نُخْرِجُ الْأُسِّيَّةَ عَامِلًا مُشْتَرَكًا: إِفْ بْرِيم إِكْس يُسَاوِي وَاحِدٌ نَاقِصُ إِكْس، فِي إِ أُسْ نَاقِصِ إِكْس.</div> | We factor out the exponential: f prime of x equals one minus x, times e to the minus x. | <div dir="rtl">f′(x) = (1 − x)e^{−x}</div>f′(x) = (1 − x)e^{−x} |
| scene 8 | 5 | The result stays on screen. e^{−x} is dimmed with the soft tone, and (1 − x) is highlighted in white. The amber accent sits on (1 − x).<br>**`إشارة f′ = إشارة (1 − x)`** | <div dir="rtl">وَإِشَارَةُ إِفْ بْرِيم هِيَ إِشَارَةُ الْعَامِلِ الْآخَرِ: وَاحِدٌ نَاقِصُ إِكْس.</div> | And the sign of f prime is the sign of the other factor: one minus x. | <div dir="rtl">إشارة f′ = إشارة العامل الآخر</div>Sign of f′ = sign of the other factor |
| scene 9 | 6.5 | The wrong line '(e^{−x})′ = e^{−x}' in white with a soft-tone cross over it and the word 'خطأ'. The amber accent sits on the missing minus sign.<br>**`✗ (e^{−x})′ = e^{−x}`** | <div dir="rtl">فَخٌّ مَعْرُوفٌ: أَنْ نَنْسَى إِشَارَةَ يُو بْرِيم، فَنَكْتُبَ الْمُشْتَقَّةَ نَفْسَ الْأُسِّيَّةِ. هَذَا خَطَأٌ.</div> | A classic trap: forgetting the sign of u prime, and writing the derivative as the exponential itself. This is wrong. | <div dir="rtl">فخ معروف: ضياع إشارة u′</div>A classic trap: losing the sign of u′ |
| scene 10 | 5 | The correct line (e^{−x})′ = −e^{−x} replaces the wrong one, in white with a soft-tone check mark. The amber accent sits on the minus sign.<br>**`✓ (e^{−x})′ = −e^{−x}`** | <div dir="rtl">الصَّحِيحُ: مُشْتَقَّةُ إِ أُسْ نَاقِصِ إِكْس تُسَاوِي نَاقِصَ إِ أُسْ نَاقِصِ إِكْس.</div> | The correct version: the derivative of e to the minus x equals minus e to the minus x. | <div dir="rtl">الصحيح: (e^{−x})′ = −e^{−x}</div>Correct: (e^{−x})′ = −e^{−x} |
| scene 11 | 6 | A big white number 48 on the blue background with a soft-tone label 'scored questions, real bac papers'. The amber accent sits on the number 48.<br>**`48`** | <div dir="rtl">فِي فَهْرَسِنَا لِأَوْرَاقِ الْبَكَالُورِيَا الْحَقِيقِيَّةِ، يَسْتَعْمِلُ هَذِهِ الْمَهَارَةَ ثَمَانِيَةٌ وَأَرْبَعُونَ سُؤَالًا مُنَقَّطًا،</div> | In our index of real bac papers, 48 scored questions use this skill, | <div dir="rtl">48 سؤالا منقطا</div>48 scored questions |
| scene 12 | 5 | A simple flat timeline line in soft tone from 2008 to 2026, with 18 small white dots on it. The amber accent sits on the number 18.<br>**`18 — 2008-2026`** | <div dir="rtl">فِي ثَمَانِيَ عَشْرَةَ سَنَةً مُخْتَلِفَةً، بَيْنَ أَلْفَيْنِ وَثَمَانِيَةٍ وَأَلْفَيْنِ وَسِتَّةٍ وَعِشْرِينَ.</div> | in 18 different years, between 2008 and 2026. | <div dir="rtl">في 18 سنة مختلفة (2008-2026)</div>In 18 different years (2008-2026) |
| end card | 4 | Blue background with the Fhemt name in white, centred. The amber accent sits on a small button shape under the text.<br>**`3 أسئلة في فهمت`** | <div dir="rtl">وَالآنَ جَرِّبُوا ثَلَاثَةَ أَسْئِلَةٍ فِي تَطْبِيقِ فْهِمْتْ.</div> | And now try 3 questions in the Fhemt app. | <div dir="rtl">جرّبوا 3 أسئلة في فهمت</div>Try 3 questions in Fhemt |

**End card:** 3 أسئلة في فهمت — And now try 3 questions in the Fhemt app.

**Sources:** `brain/math_ch02.json#skill_cards/M-EXP-07`, `MC-MATH-032`, `brain/math/bac_steps.json#3004/count/M-EXP-07`

**Sympy check: ALL PASS** (6/6)
- PASS · Derivative of e^{u(x)} is u′(x)·e^{u(x)} · `diff(exp(u(x)), x)` = `diff(u(x), x)*exp(u(x))` · exact (|diff| = 0)
- PASS · Product rule: (uv)′ = u′v + uv′ · `diff(u(x)*v(x), x)` = `diff(u(x), x)*v(x) + u(x)*diff(v(x), x)` · exact (|diff| = 0)
- PASS · (e^{−x})′ = −e^{−x} · `diff(exp(-x), x)` = `-exp(-x)` · exact (|diff| = 0)
- PASS · The wrong version (e^{−x})′ = e^{−x} is false · `diff(exp(-x), x)` ≠ `exp(-x)` · numeric spot check at 6 points
- PASS · For f(x) = x e^{−x}, f′(x) = (1 − x)e^{−x} · `diff(x*exp(-x), x)` = `(1 - x)*exp(-x)` · exact (|diff| = 0)
- PASS · Unfactored form 1×e^{−x} + x×(−e^{−x}) equals f′(x) · `1*exp(-x) + x*(-exp(-x))` = `diff(x*exp(-x), x)` · exact (|diff| = 0)

**Numbers not found in the source pack (review):** end card voice_en: 3; end card caption_en: 3; end card on_screen: 3

**Writer could not source (left out):** Reading u as «يُو» and v as «فِي» aloud is our assumption following the French-letter convention; it is not in the pronunciation table and needs native check.; The real bac item (Bac 2022, Subject 2, Exercise 4, Q2a) is in the pack but not used in this script, to stay within the length.

---

## KEY-P-NUC-05 — Half-life in one minute

**زَمَنُ نِصْفِ الْعُمُرِ في دَقِيقَةٍ**

- Type: **key_idea** · subject phy · ids: `{"module": "3002", "batch": "phy_ch01", "skill": "P-NUC-05"}`
- Target length: 60-90 s · estimated from voice: **70 s** (160 Arabic words at 2.3 w/s) · scene timings add up to 85 s
- Tashkeel on voice lines: 100.0 % of words · voice lines Arabic-only: yes
- Cost of this script (batch): $0.0658 · tokens in 1801 + cache read 0 + cache write 6770, out 10089

**HOOK (first 3 s)** — What is the half-life?

| # | s | on screen (visual) | voice ar | voice en | caption ar / en |
|---|---|---|---|---|---|
| hook | 3 | Physics purple background (#5B3FA0). A grid of 8 white dots (nuclei); 4 of them fade to the soft tone #CBBDF0. Exactly one amber #FFB703 element: a small clock arrow pointing at the 4 faded dots.<br>**`t½ = ?`** | <div dir="rtl">مَا الزَّمَنُ الَّذِي يَتَفَكَّكُ فِيهِ نِصْفُ الْأَنْوِيَةِ؟</div> | What is the time in which half of the nuclei decay? | <div dir="rtl">ما هو زمن نصف العمر؟</div>What is the half-life? |
| scene 1 | 5 | Same dot grid on purple background. Half of the dots are shown in soft tone with a white bracket around them. Amber accent: the bracket label t½ on the time axis.<br>**`t½`** | <div dir="rtl">زَمَنُ نِصْفِ الْعُمُرِ هُوَ الزَّمَنُ الَّذِي يَتَفَكَّكُ خِلَالَهُ نِصْفُ الْأَنْوِيَةِ.</div> | The half-life is the time during which half of the nuclei decay. | <div dir="rtl">نصف الأنوية يتفكك</div>Half of the nuclei decay |
| scene 2 | 9 | The formula written big in white on the purple background; τ = 1/λ in the soft tone below. Amber accent: the ln2 in the numerator.<br>**`t½ = ln2/λ = 0,693 τ`** | <div dir="rtl">تِي نِصْفِ الْعُمُرِ يُسَاوِي لُوغَارِيتْم اثْنَيْنِ عَلَى لَامْدَا. وَيُسَاوِي أَيْضًا صِفْر فَاصِل سِتَّة تِسْعَة ثَلَاثَة ضَرْب تُو.</div> | t half equals ln2 over lambda. It also equals 0.693 times tau. | <div dir="rtl">t½ = ln2/λ = 0,693 τ</div>t½ = ln2/λ = 0.693 τ |
| scene 3 | 6 | A row of bars on the purple background, each bar half the height of the previous one (white bars, dark #3A2869 zone behind). Amber accent: the last bar with the label N₀/2ⁿ.<br>**`N₀ → N₀/2 → N₀/4 → N₀/2ⁿ`** | <div dir="rtl">كُلُّ نِصْفِ عُمُرٍ يَقْسِمُ الْعَدَدَ عَلَى اثْنَيْنِ. فَبَعْدَ إِنْ مِنْهَا يَبْقَى إِنْ صِفْر عَلَى اثْنَيْنِ أُسْ إِنْ.</div> | Each half-life divides the number by two. So after n of them, N0 over 2 to the n remains. | <div dir="rtl">بعد n نصف عمر: N₀/2ⁿ</div>After n half-lives: N₀/2ⁿ |
| scene 4 | 13 | Problem card on the purple background, white text, data in the soft tone. Amber accent: the question marks next to t½ and next to the 800 nuclei.<br>**`λ = 0,0693 / jour ; N₀ = 800 ; t = 30 jours`** | <div dir="rtl">لَامْدَا يُسَاوِي صِفْر فَاصِل صِفْر سِتَّة تِسْعَة ثَلَاثَة لِكُلِّ يَوْمٍ. نَحْسُبُ تِي نِصْفِ الْعُمُرِ، ثُمَّ مَا يَبْقَى مِنْ ثَمَانِمِائَةِ نَوَاةٍ بَعْدَ ثَلَاثِينَ يَوْمًا.</div> | Lambda equals 0.0693 per day. We find t half, then what remains of 800 nuclei after 30 days. | <div dir="rtl">مثال: λ = 0,0693 لكل يوم</div>Example: λ = 0.0693 per day |
| scene 5 | 10 | Step 1 written in white on the purple background, the division drawn as a flat fraction. Amber accent: the result 10 days.<br>**`t½ = 0,693 / 0,0693 = 10 jours`** | <div dir="rtl">تِي نِصْفِ الْعُمُرِ يُسَاوِي صِفْر فَاصِل سِتَّة تِسْعَة ثَلَاثَة عَلَى صِفْر فَاصِل صِفْر سِتَّة تِسْعَة ثَلَاثَة، أَيْ عَشَرَةُ أَيَّامٍ.</div> | t half equals 0.693 over 0.0693, that is ten days. | <div dir="rtl">t½ = 10 أيام</div>t½ = 10 days |
| scene 6 | 9 | A timeline on the purple background with three equal white segments of 10 days, ending at 30 days; beside it 800 → 400 → 200 → 100 in white. Amber accent: the final 100.<br>**`30 j = 3 t½ ; 800/2³ = 100`** | <div dir="rtl">ثَلَاثُونَ يَوْمًا هِيَ ثَلَاثَةُ أَنْصَافِ عُمُرٍ. يَبْقَى ثَمَانِمِائَةٍ عَلَى اثْنَيْنِ أُسْ ثَلَاثَةٍ، أَيْ مِائَةُ نَوَاةٍ.</div> | Thirty days is three half-lives. 800 over 2 to the 3 remains, that is 100 nuclei. | <div dir="rtl">يبقى 100 نواة</div>100 nuclei remain |
| scene 7 | 13 | Two white marks on a decay curve on the purple background: one at τ with the label 37 %, one at t½ with the label 50 %. A big white cross over the label mix-up between τ and t½. Amber accent: the 37 % mark at τ.<br>**`τ → 37 %   \|   t½ → 50 %`** | <div dir="rtl">فَخٌّ مَعْرُوفٌ: خَلْطُ ثَابِتِ الزَّمَنِ تُو بِزَمَنِ نِصْفِ الْعُمُرِ. عِنْدَ تُو يَبْقَى سَبْعَةٌ وَثَلَاثُونَ بِالْمِائَةِ، وَعِنْدَ تِي نِصْفِ الْعُمُرِ يَبْقَى خَمْسُونَ بِالْمِائَةِ.</div> | A classic trap: mixing up the time constant tau with the half-life. At tau, 37 percent remains, and at t half, 50 percent remains. | <div dir="rtl">فخ: الخلط بين τ و t½</div>Trap: mixing τ and t½ |
| scene 8 | 3 | The formula in white on the purple background, with the wrong versions λ × ln2 and λ/ln2 crossed out in the soft tone. Amber accent: ln2 on top in the correct formula.<br>**`t½ = ln2/λ`** | <div dir="rtl">وَتَذَكَّرُوا: لُوغَارِيتْم اثْنَيْنِ فِي الْبَسْطِ.</div> | And remember: ln2 is in the numerator. | <div dir="rtl">ln2 في البسط</div>ln2 on top |
| scene 9 | 10 | A simple white bar-chart style card on the purple background with the count 34 big in the centre. Amber accent: the number 34.<br>**`34 — 2008-2026`** | <div dir="rtl">فِي فِهْرِسِنَا لِامْتِحَانَاتِ الْبَاكَالُورِيَا الْحَقِيقِيَّةِ، أَرْبَعَةٌ وَثَلَاثُونَ سُؤَالًا مُنَقَّطًا تَخُصُّ هَذِهِ الْمَهَارَةَ، بَيْنَ أَلْفَيْنِ وَثَمَانِيَةٍ وَأَلْفَيْنِ وَسِتَّةٍ وَعِشْرِينَ.</div> | In our index of real bac papers, 34 scored questions use this skill, between 2008 and 2026. | <div dir="rtl">34 سؤالا في فهرسنا (2008-2026)</div>34 scored questions in our index (2008-2026) |
| end card | 4 | Purple background, the word Fhemt in white in the centre. Amber accent: a small play-style arrow next to the word '3 questions'.<br>**`Fhemt — 3 questions`** | <div dir="rtl">وَالآنَ جَرِّبُوا ثَلَاثَةَ أَسْئِلَةٍ فِي تَطْبِيقِ فْهِمْتْ.</div> | Now try 3 questions in the Fhemt app. | <div dir="rtl">جرّبوا 3 أسئلة في فهمت</div>Try 3 questions in Fhemt |

**End card:** Fhemt — 3 questions — Now try 3 questions in the Fhemt app.

**Sources:** `out/3002/chapter_01/source.json#chapter.title`, `brain/phy_ch01.json#skill_cards/P-NUC-05`, `MC-PHY-014`, `MC-PHY-015`, `MC-PHY-016`, `brain/phy/bac_steps.json#3002/count/P-NUC-05`

**Sympy check: ALL PASS** (10/10)
- PASS · t_half = ln2/lambda equals 0.693 times tau where tau = 1/lambda (symbolic form) · `log(2)/lam` = `log(2)*(1/lam)` · exact (|diff| = 0)
- PASS · ln2 is approximately 0.693 · `log(2)` = `0.693` · tolerance 0.001 (|diff| = 0.000147)
- PASS · 0.693 / 0.0693 = 10 · `Rational(693,1000)/Rational(693,10000)` = `10` · exact (|diff| = 0)
- PASS · 30 days / 10 days = 3 half-lives · `Rational(30,10)` = `3` · exact (|diff| = 0)
- PASS · 800 / 2^3 = 100 · `800/2**3` = `100` · exact (|diff| = 0)
- PASS · After n half-lives N0 exp(-n ln2) = N0/2^n · `N0*exp(-n*log(2))` = `N0/2**n` · exact (|diff| = 0)
- PASS · WRONG: lambda x ln2 is not t_half = ln2/lambda · `lam*log(2)` ≠ `log(2)/lam` · numeric spot check at 6 points
- PASS · WRONG: lambda/ln2 is not t_half = ln2/lambda · `lam/log(2)` ≠ `log(2)/lam` · numeric spot check at 6 points
- PASS · At t = tau, about 37 percent remains: exp(-1) is about 0.37 · `exp(-1)` = `0.37` · tolerance 0.005 (|diff| = 0.00212)
- PASS · At t = t_half, 50 percent remains: exp(-ln2) = 1/2 · `exp(-log(2))` = `Rational(1,2)` · exact (|diff| = 0)

**Numbers not found in the source pack (review):** scene 3 on_screen: 4

**Writer could not source (left out):** The decay law N(t) = N0 e^(-λt) is not in the source pack, so it is not shown; the 37 % and 50 % values come from the misconception fix text only.; The number of different years (16) is in the pack but was left out to keep the script short.; The advice to convert λ to s⁻¹ when needed is in the pack but was left out for time.; No real bac item (real_bac_item is empty), so no bac question is quoted.; Digit-by-digit reading of decimals (0,693 and 0,0693) and reading t½ as «تِي نِصْفِ الْعُمُرِ» are pronunciation choices that need native check.

---

## KEY-C-KIN-03 — Advancement table: who runs out first?

**جدول التقدم: من ينفد أولًا؟**

- Type: **key_idea** · subject chem · ids: `{"module": "3003", "batch": "chem_ch01", "skill": "C-KIN-03"}`
- Target length: 60-90 s · estimated from voice: **64 s** (148 Arabic words at 2.3 w/s) · scene timings add up to 82 s
- Tashkeel on voice lines: 100.0 % of words · voice lines Arabic-only: yes
- Cost of this script (batch): $0.0529 · tokens in 2789 + cache read 0 + cache write 6770, out 7305

**HOOK (first 3 s)** — Which reactant runs out first?

| # | s | on screen (visual) | voice ar | voice en | caption ar / en |
|---|---|---|---|---|---|
| hook | 3 | Background #A0562A. Two white flat beakers side by side, each with a small soft-tone (#F2CDB4) question mark above it. One amber #FFB703 question mark sits above the pair, at the centre.<br>**`x_max = ?`** | <div dir="rtl">أَيُّ مُتَفَاعِلٍ يَنْفَدُ أَوَّلًا؟</div> | Which reactant runs out first? | <div dir="rtl">أي متفاعل ينفد أولًا؟</div>Which reactant runs out first? |
| scene 1 | 9 | Two white formula cards appear one after the other on the #A0562A background. Soft-tone (#F2CDB4) labels sit below them: C, V and m, M. The amber accent is on the word n, the amount of matter, at the top.<br>**`n = C·V   or   n = m/M`** | <div dir="rtl">أَوَّلًا، نَحْسُبُ الكَمِّيَّاتِ الِابْتِدَائِيَّةَ. إِنْ يُسَاوِي سِي ضَرْبَ فِي، أَوْ إِنْ يُسَاوِي إِمْ عَلَى إِمْ.</div> | First, we compute the initial amounts. n equals C times V, or n equals m over M. | <div dir="rtl">نحسب الكميات الابتدائية</div>Compute the initial amounts |
| scene 2 | 6 | A white table frame with a dark (#6B3719) filled header row. Soft-tone lines divide the columns. The amber accent is on the cell holding n(X) = n0 − a·x.<br>**`n(X) = n0 − a·x`** | <div dir="rtl">فِي جَدْوَلِ التَّقَدُّمِ، كَمِّيَّةُ المُتَفَاعِلِ: إِنْ صِفْر نَاقِص أَ ضَرْبَ إِكْس.</div> | In the advancement table, the amount of a reactant is: n zero minus a times x. | <div dir="rtl">n(X) = n0 − a·x</div>n(X) = n0 − a·x |
| scene 3 | 11 | Two white bars of different heights, each labelled with n0/a in soft tone. The shorter bar is highlighted with the amber accent and labelled x_max. A white arrow points from it to the word 'limiting'.<br>**`x_max = smallest n0/a`** | <div dir="rtl">لِنَجِدَ إِكْس مَاكْس، نَقْسِمُ كُلَّ كَمِّيَّةٍ ابْتِدَائِيَّةٍ عَلَى مُعَامِلِهَا. أَصْغَرُ نِسْبَةٍ هِيَ إِكْس مَاكْس، وَالمُتَفَاعِلُ المُوَافِقُ لَهَا هُوَ المُحِدُّ.</div> | To find x_max, divide each initial amount by its coefficient. The smallest ratio is x_max, and the matching reactant is the limiting one. | <div dir="rtl">أصغر n0/a هي x_max</div>The smallest n0/a is x_max |
| scene 4 | 8 | Two white bars of equal height with a soft-tone equals sign between them. Below, a white line: x_f = x_max. The amber accent is on the equals sign between the bars.<br>**`equal ratios → stoichiometric mixture;  complete: x_f = x_max`** | <div dir="rtl">وَإِذَا تَسَاوَتِ النِّسَبُ، فَالمَزِيجُ سْتُوكْيُومِتْرِيٌّ. وَفِي التَّحَوُّلِ التَّامِّ: إِكْس إِفْ يُسَاوِي إِكْس مَاكْس.</div> | If the ratios are equal, the mixture is stoichiometric. In a complete transformation: x_f equals x_max. | <div dir="rtl">تام: x_f = x_max</div>Complete: x_f = x_max |
| scene 5 | 11 | The white equation H2O2 + 2I⁻ is centred. Under each reactant a soft-tone label shows its initial amount. The amber accent is on the number 2, the coefficient of I⁻.<br>**`H2O2 + 2I⁻   n0(H2O2) = 4,5 mmol   n0(I⁻) = 6,0 mmol`** | <div dir="rtl">لِنُطَبِّقْ: آشْ دُو أُو دُو زَائِد اثْنَانِ آيْ نَاقِص. مِنَ الأَوَّلِ أَرْبَعَةٌ فَاصِل خَمْسَةٌ مِيلِي مُول، وَمِنَ الثَّانِي سِتَّةٌ مِيلِي مُول.</div> | Let's apply it: H2O2 plus 2 I minus. We have 4.5 mmol of the first and 6.0 mmol of the second. | <div dir="rtl">H2O2 + 2I⁻: 4,5 و 6,0 mmol</div>H2O2 + 2I⁻: 4.5 and 6.0 mmol |
| scene 6 | 8 | Two white fraction lines appear one after the other: 4,5/1 = 4,5 and 6,0/2 = 3,0. The amber accent is on the result 3,0.<br>**`4,5/1 = 4,5     6,0/2 = 3,0 mmol`** | <div dir="rtl">أَرْبَعَةٌ فَاصِل خَمْسَةٌ عَلَى وَاحِدٍ تُسَاوِي أَرْبَعَةً فَاصِل خَمْسَةً. وَسِتَّةٌ عَلَى اثْنَيْنِ تُسَاوِي ثَلَاثَةً مِيلِي مُول.</div> | 4.5 over 1 equals 4.5. And 6 over 2 equals 3 mmol. | <div dir="rtl">نقسم على المعامل</div>Divide by the coefficient |
| scene 7 | 11 | The two values 4,5 and 3,0 side by side in white, with 3,0 circled in amber. A dark (#6B3719) filled bar for I⁻ is empty, and a short white remainder bar of 1,5 mmol is shown for H2O2.<br>**`x_max = 3,0 mmol, I⁻ limiting; 1,5 mmol of H2O2 remains`** | <div dir="rtl">الأَصْغَرُ ثَلَاثَةٌ، إِذَنْ آيْ نَاقِص هُوَ المُحِدُّ، وَإِكْس مَاكْس يُسَاوِي ثَلَاثَةَ مِيلِي مُول. وَيَبْقَى وَاحِدٌ فَاصِل خَمْسَةٌ مِيلِي مُول مِنْ آشْ دُو أُو دُو.</div> | The smallest is 3, so I minus is limiting, and x_max equals 3 mmol. 1.5 mmol of H2O2 remains. | <div dir="rtl">x_max = 3,0 mmol، I⁻ محد</div>x_max = 3.0 mmol, I⁻ limiting |
| scene 8 | 10 | A white crossed-out label reads 'largest n0/a' (marked clearly as WRONG with a soft-tone cross). Beside it, a white tick next to 'smallest n0/a'. The amber accent is on the word 'smallest'.<br>**`✗ largest n0/a   ✓ smallest n0/a`** | <div dir="rtl">انْتَبِهُوا لِفَخٍّ مَعْرُوفٍ: أَخْذُ أَكْبَرِ نِسْبَةٍ بَدَلَ أَصْغَرِهَا. التَّفَاعُلُ يَتَوَقَّفُ عِنْدَمَا يَنْفَدُ أَوَّلُ مُتَفَاعِلٍ، أَيْ عِنْدَ أَصْغَرِ نِسْبَةٍ.</div> | Watch out for a classic trap: taking the largest ratio instead of the smallest. The reaction stops when the first reactant runs out, that is, at the smallest ratio. | <div dir="rtl">التفاعل يتوقف عند أصغر نسبة</div>The reaction stops at the smallest ratio |
| end card | 5 | Background #A0562A. The word Fhemt in white, large and centred, with a soft-tone line 'try 3 questions' below it. The amber accent is a small dot on the end of that line.<br>**`Fhemt — 3 questions`** | <div dir="rtl">وَالآنَ جَرِّبُوا ثَلَاثَةَ أَسْئِلَةٍ فِي تَطْبِيقِ فْهِمْتْ.</div> | Now try 3 questions in the Fhemt app. | <div dir="rtl">جرّبوا 3 أسئلة في فهمت</div>Try 3 questions in Fhemt |

**End card:** Fhemt — 3 questions — Now try 3 questions in the Fhemt app.

**Sources:** `brain/chem_ch01.json#skill_cards/C-KIN-03`, `MC-CHEM-007`

**Sympy check: ALL PASS** (5/5)
- PASS · 4.5/1 = 4.5 (ratio for H2O2) · `Rational(9,2)/1` = `Rational(9,2)` · exact (|diff| = 0)
- PASS · 6.0/2 = 3.0 (ratio for I-) · `Rational(6,1)/2` = `3` · exact (|diff| = 0)
- PASS · With x_max = 3.0, 1.5 mmol of H2O2 remains: 4.5 - 3.0 = 1.5 · `Rational(9,2) - 3` = `Rational(3,2)` · exact (|diff| = 0)
- PASS · With x_max = 3.0, I- is fully consumed: 6.0 - 2*3.0 = 0 · `6 - 2*3` = `0` · exact (|diff| = 0)
- PASS · Wrong choice: taking the largest ratio 4.5 as x_max is NOT equal to the correct x_max = 3.0 · `Rational(9,2)` ≠ `3` · exact (|diff| = 1.5)

**Writer could not source (left out):** No bac-index count used in this key_idea script (not required by the format).; Full chemical names of H2O2 and I- are not given in the pack, so the voice reads the formulas as letters.; The name of x_max (maximum advancement) is not defined in the pack, so the voice reads it as 'x max'.

---

## MIST-MC-MATH-001 — A common mistake with the exponential: adding exponents in a sum

**خَطَأٌ شَائِعٌ مَعَ الدَّالَّةِ الأُسِّيَّة: جَمْعُ الأُسُسِ فِي مَجْمُوع**

- Type: **mistake** · subject math · ids: `{"module": "3004", "batch": "math_ch02", "misconception": "MC-MATH-001"}`
- Target length: 30-45 s · estimated from voice: **37 s** (85 Arabic words at 2.3 w/s) · scene timings add up to 42 s
- Tashkeel on voice lines: 100.0 % of words · voice lines Arabic-only: yes
- Cost of this script (batch): $0.0452 · tokens in 1887 + cache read 0 + cache write 6770, out 5961

**HOOK (first 3 s)** — Is this correct?

| # | s | on screen (visual) | voice ar | voice en | caption ar / en |
|---|---|---|---|---|---|
| hook | 3 | Dark blue (#2F4FA8) background. Big white formula e^a + e^b = e^(a+b) with a large red-free WRONG mark: a white cross drawn over it and the word WRONG. The single amber #FFB703 accent is a question mark next to the formula.<br>**`eᵃ + eᵇ = e^{a+b} ?`** | <div dir="rtl">هَلْ هَذَا صَحِيحٌ؟</div> | Is this correct? | <div dir="rtl">هل هذا صحيح؟</div>Is this correct? |
| scene 1 | 9 | Same dark blue background. The wrong formula eᵃ + eᵇ = e^{a+b} in white, crossed out with a white X and a small label 'WRONG' in the soft tone #AFC0EE. The amber accent sits on the + sign between eᵃ and eᵇ, the key point of the mistake.<br>**`eᵃ + eᵇ ≠ e^{a+b}`** | <div dir="rtl">خَطَأٌ شَائِعٌ: جَمْعُ الأُسُسِ فِي مَجْمُوعٍ. إِ أُسْ أَ زَائِدُ إِ أُسْ بِي، لَا تُسَاوِي إِ أُسْ أَ زَائِدُ بِي.</div> | A common mistake: adding the exponents in a sum. e to the a plus e to the b does not equal e to the a plus b. | <div dir="rtl">خطأ شائع: جمع الأسس في مجموع</div>Common mistake: adding exponents in a sum |
| scene 2 | 5 | Three soft-tone (#AFC0EE) labels on the dark blue background: 'product', 'quotient', 'power', each with a white tick. Below them a white 'sum' label with a white X. The amber accent is on the word 'sum'.<br>**`جداء · قسمة · قوة ✓   مجموع ✗`** | <div dir="rtl">هَذِهِ القَوَاعِدُ لِلْجُدَاءِ وَالقِسْمَةِ وَالقُوَّةِ فَقَطْ. أَمَّا المَجْمُوعُ فَيَبْقَى كَمَا هُوَ.</div> | These rules are for the product, the quotient and the power only. The sum stays as it is. | <div dir="rtl">القواعد للجداء والقسمة والقوة فقط</div>The rules are for product, quotient, power only |
| scene 3 | 7 | White formula eᵃ × eᵇ = e^{a+b} on the dark blue background with a white tick. A dark (#1E3275) filled band behind it. The amber accent sits on the × sign.<br>**`eᵃ × eᵇ = e^{a+b}`** | <div dir="rtl">الصَّحِيحُ: إِ أُسْ أَ ضَرْب إِ أُسْ بِي يُسَاوِي إِ أُسْ أَ زَائِدُ بِي.</div> | The correct version: e to the a times e to the b equals e to the a plus b. | <div dir="rtl">الصحيح: الجداء يجمع الأسس</div>Correct: the product adds the exponents |
| scene 4 | 7 | Dark blue background. White text of the problem: A = (e^{2x} × e^{1−x}) / eˣ. Only flat shapes, a dark (#1E3275) box behind it. The amber accent is on the product e^{2x} × e^{1−x} in the numerator.<br>**`A = (e^{2x} × e^{1−x}) / eˣ`** | <div dir="rtl">مِثَالٌ: لِنُبَسِّطْ إِ أُسْ اثْنَيْ إِكْس ضَرْب إِ أُسْ وَاحِدٍ نَاقِص إِكْس، عَلَى إِ أُسْ إِكْس.</div> | Example: let's simplify e to the 2x times e to the 1 minus x, over e to the x. | <div dir="rtl">مثال: لنبسّط A</div>Example: let's simplify A |
| scene 5 | 6 | Two lines written one after the other in white on dark blue: e^{2x} × e^{1−x} = e^{x+1}, then e^{x+1} / eˣ = e. The amber accent sits on the final result e.<br>**`e^{2x+1−x} = e^{x+1} ; e^{x+1−x} = e ; A = e`** | <div dir="rtl">الجُدَاءُ يُعْطِي إِ أُسْ إِكْس زَائِد وَاحِد. ثُمَّ القِسْمَةُ تُعْطِي إِ.</div> | The product gives e to the x plus 1. Then the quotient gives e. | <div dir="rtl">الجداء ثم القسمة: A = e</div>Product, then quotient: A = e |
| end card | 5 | Dark blue background, white text of the rule eᵃ × eᵇ = e^{a+b}, the word Fhemt in white below. The amber accent underlines the word 'product' in the rule.<br>**`الجداء فقط يجمع الأسس · Fhemt`** | <div dir="rtl">تَذَكَّرُوا: الجُدَاءُ فَقَطْ يَجْمَعُ الأُسُسَ. جَرِّبُوا أَسْئِلَةً فِي تَطْبِيقِ فْهِمْتْ.</div> | Remember: only the product adds the exponents. Try some questions in the Fhemt app. | <div dir="rtl">الجداء فقط يجمع الأسس</div>Only the product adds exponents |

**End card:** الجداء فقط يجمع الأسس · Fhemt — Remember: only the product adds the exponents. Try some questions in the Fhemt app.

**Sources:** `MC-MATH-001`, `brain/math_ch02.json#skill_cards/M-EXP-01`, `out/3004/chapter_02/extras.json#q_022`

**Sympy check: ALL PASS** (5/5)
- PASS · The wrong move: e^a + e^b = e^(a+b) is NOT true in general · `exp(a) + exp(b)` ≠ `exp(a + b)` · numeric spot check at 6 points
- PASS · The correct rule: e^a × e^b = e^(a+b) · `exp(a)*exp(b)` = `exp(a + b)` · exact (|diff| = 0)
- PASS · Worked example step 1: e^(2x) × e^(1−x) = e^(x+1) · `exp(2*x)*exp(1 - x)` = `exp(x + 1)` · exact (|diff| = 0)
- PASS · Worked example step 2: e^(x+1) / e^x = e · `exp(x + 1)/exp(x)` = `E` · exact (|diff| = 0)
- PASS · Worked example answer: A = (e^(2x) × e^(1−x)) / e^x = e · `(exp(2*x)*exp(1 - x))/exp(x)` = `E` · exact (|diff| = 0)

**Writer could not source (left out):** No numeric counterexample was given for why e^a + e^b differs from e^(a+b), because the pack has none; the video only states the rule from the pack.; The bac-index count for M-EXP-01 (1 question, 2010) was left out: it is not needed for this short mistake video.; Quiz item q_022 (not a real bac item) was not used in the script to keep the video within 45 seconds.

---

## MIST-MC-SVT-001 — Common mistake: RNA vs DNA

**خطأ شائع: الـ ARN والـ ADN**

- Type: **mistake** · subject svt · ids: `{"module": "3001", "batch": "svt_se01", "misconception": "MC-SVT-001"}`
- Target length: 30-45 s · estimated from voice: **31 s** (72 Arabic words at 2.3 w/s) · scene timings add up to 39 s
- Tashkeel on voice lines: 100.0 % of words · voice lines Arabic-only: yes
- Cost of this script (batch): $0.0433 · tokens in 1946 + cache read 0 + cache write 6770, out 5560

**HOOK (first 3 s)** — A well-known trap

| # | s | on screen (visual) | voice ar | voice en | caption ar / en |
|---|---|---|---|---|---|
| hook | 3 | SVT base #1E7A5C background. A white card reads 'ARN' with two short white lines under it: 'thymine' and 'two strands'. A big white X is drawn across the card to mark it as WRONG. The single amber #FFB703 accent is on the X.<br>**`ARN = تيمين + سلسلتان ✗`** | <div dir="rtl">فَخٌّ مَعْرُوفٌ فِي الأَحْمَاضِ النَّوَوِيَّةِ!</div> | A well-known trap with the nucleic acids! | <div dir="rtl">فخ معروف في الأحماض النووية</div>A well-known trap |
| scene 1 | 4 | The same wrong card stays, with a small white 'خطأ / WRONG' tag. Flat shapes in soft tone #B4E6D2: a single thin strand and a double strand placed side by side. A white cross sits over the RNA with the double strand. No amber here, since the amber accent is already used on the hook X in this part.<br>**`ARN ≠ تيمين، سلسلتان ✗`** | <div dir="rtl">خَطَأٌ: نَنْسُبُ لِلْحَمْضِ الرِّيبِيِّ التِّيمِينَ وَسَلْسِلَتَيْنِ.</div> | Mistake: we give RNA thymine and two strands. | <div dir="rtl">خطأ: تيمين وسلسلتان للـ ARN</div>Wrong: thymine and two strands for RNA |
| scene 2 | 5 | The wrong features slide over to a second white card labelled 'ADN'. Three soft-tone (#B4E6D2) lines inside it: deoxyribose, thymine, two strands (a double strand drawn in white). Amber accent on the word 'thymine'.<br>**`ADN: سكر منقوص الأوكسجين + تيمين + سلسلتان`** | <div dir="rtl">هٰذِهِ صِفَاتُ الحَمْضِ النَّوَوِيِّ: سُكَّرٌ مَنْقُوصُ الأُوكْسِجِينِ، وَتِيمِينٌ، وَسَلْسِلَتَانِ.</div> | These are the features of DNA: deoxyribose, thymine, and two strands. | <div dir="rtl">هذه صفات الـ ADN</div>These are DNA's features |
| scene 3 | 4 | A white card labelled 'ARN' with a green check mark. Inside: ribose, uracil, and ONE single white strand drawn as a thin wavy line. Amber accent on the word 'uracil'.<br>**`ARN: ريبوز + يوراسيل + سلسلة واحدة ✓`** | <div dir="rtl">الصَّوَابُ: الحَمْضُ الرِّيبِيُّ فِيهِ رِيبُوز، وَيُورَاسِيل، وَسَلْسِلَةٌ وَاحِدَةٌ.</div> | The right answer: RNA has ribose, uracil, and one strand. | <div dir="rtl">الصواب: ريبوز + يوراسيل + سلسلة واحدة</div>Right: ribose + uracil + one strand |
| scene 4 | 5 | Side-by-side comparison table in white and soft tone on the dark #124D3A panel: ARN column (ribose, uracil, one strand) and ADN column (deoxyribose, thymine, two strands). Amber accent on the dividing line between the two columns.<br>**`ARN: ريبوز · يوراسيل · 1   \|   ADN: منقوص الأوكسجين · تيمين · 2`** | <div dir="rtl">أَمَّا الحَمْضُ النَّوَوِيُّ فَفِيهِ رِيبُوز مَنْقُوصُ الأُوكْسِجِينِ، وَتِيمِين، وَسَلْسِلَتَانِ.</div> | DNA, on the other hand, has deoxyribose, thymine, and two strands. | <div dir="rtl">الـ ADN: منقوص الأوكسجين + تيمين + سلسلتان</div>DNA: deoxyribose + thymine + two strands |
| scene 5 | 7 | Timeline in white: a cell drawn as a white circle with a smaller soft-tone circle inside (nucleus). At 3 min the label (small dots) is inside the nucleus; at 15 min the dots are in the cytoplasm. Amber accent on the dots in the nucleus at 3 min.<br>**`3 دقائق: النواة — 15 دقيقة: الهيولى`** | <div dir="rtl">مِثَالٌ: يُورَاسِيل مُشِعٌّ ظَهَرَ بَعْدَ ثَلَاثِ دَقَائِقَ فِي النَّوَاةِ، وَبَعْدَ خَمْسَ عَشْرَةَ دَقِيقَةً فِي الهَيُولَى.</div> | Example: labelled uracil appeared after three minutes in the nucleus, and after fifteen minutes in the cytoplasm. | <div dir="rtl">3 دقائق: النواة. 15 دقيقة: الهيولى</div>3 min: nucleus. 15 min: cytoplasm |
| scene 6 | 7 | Same cell. A white arrow goes from the nucleus to the cytoplasm, labelled 'ARN'. Soft-tone text: 'uracil → ARN only'. Amber accent on the arrowhead.<br>**`اليوراسيل ← ARN فقط: يُصنع في النواة ثم ينتقل إلى الهيولى`** | <div dir="rtl">اليُورَاسِيل يَدْخُلُ الحَمْضَ الرِّيبِيَّ فَقَطْ، فَهُوَ يُصْنَعُ فِي النَّوَاةِ ثُمَّ يَنْتَقِلُ إِلَى الهَيُولَى.</div> | Uracil enters only RNA, so it is made in the nucleus and then moves to the cytoplasm. | <div dir="rtl">الـ ARN يُصنع في النواة ثم ينتقل</div>RNA is made in the nucleus, then moves out |
| end card | 4 | SVT base #1E7A5C background, the word 'Fhemt' in white, centered. The single amber #FFB703 accent is a small underline beneath it. The soft-tone line shows the chapter name 'تركيب البروتين'.<br>**`Fhemt`** | <div dir="rtl">جَرِّبُوا أَسْئِلَةً عَنْ هٰذَا فِي تَطْبِيقِ فْهِمْتْ.</div> | Try questions about this in the Fhemt app. | <div dir="rtl">جرّبوا أسئلة في فهمت</div>Try questions in Fhemt |

**End card:** Fhemt — Try questions about this in the Fhemt app.

**Sources:** `MC-SVT-001`, `brain/svt_se01.json#skill_cards/S-PROT-01`, `out/3001/chapter_01/extras.json#q_001`

**Sympy check:** no maths in this script (nothing to check).

**Writer could not source (left out):** No statement about how many students make this mistake (our data has no numbers on that).; The bac-index count (34 questions, 13 years) was not used, to keep the video short.; The quiz question q_001 was not quoted, as it is not a real bac item (real_bac: false); it is only referenced as the practice link.; The Arabic reading of ARN/ADN as «الحمض الريبي» / «الحمض النووي» follows the pronunciation table and needs a native check.

---

## MKT-BAC30-2021-S2-E2-Q3 — Bac 2021: the limit of ln(x+1) − ln(x+2)

**بكالوريا 2021: نهاية ln(x+1) − ln(x+2)**

- Type: **marketing_bac** · subject math · ids: `{"module": "3004", "batch": "math_ch02", "skill": "M-EXP-09", "practice_id": "p_08"}`
- Target length: 15-45 s · estimated from voice: **38 s** (87 Arabic words at 2.3 w/s) · scene timings add up to 41 s
- Tashkeel on voice lines: 100.0 % of words · voice lines Arabic-only: yes
- Cost of this script (batch): $0.0462 · tokens in 1387 + cache read 0 + cache write 6770, out 6254

**HOOK (first 3 s)** — A real bac question

| # | s | on screen (visual) | voice ar | voice en | caption ar / en |
|---|---|---|---|---|---|
| hook | 3.5 | Dark Maths-blue (#2F4FA8) background. The limit expression appears in big white flat text. A white question mark sits beside it, and the amber #FFB703 accent is on the question mark.<br>**`lim [ln(x+1) − ln(x+2)] = ?`** | <div dir="rtl">سُؤَالٌ حَقِيقِيٌّ مِنَ البَكَالُورْيَا. هَلْ تَعْرِفُونَ جَوَابَهُ؟</div> | A real question from the bac. Do you know its answer? | <div dir="rtl">سؤال حقيقي من البكالوريا</div>A real bac question |
| scene 1 | 5 | A flat dark-blue (#1E3275) label card with white text giving the bac details (2021, June, Experimental Sciences, Subject 2, Exercise 2). The amber accent underlines the year 2021.<br>**`بكالوريا 2021 (جوان) — علوم تجريبية — الموضوع 2 — التمرين 2`** | <div dir="rtl">بَكَالُورْيَا جُوَان أَلْفَيْنِ وَوَاحِدٍ وَعِشْرِين، العُلُومُ التَّجْرِيبِيَّةُ، المَوْضُوعُ الثَّانِي.</div> | Bac June 2021, Experimental Sciences, Subject 2. | <div dir="rtl">بكالوريا 2021 — علوم تجريبية</div>Bac 2021 — Experimental Sciences |
| scene 2 | 8 | The question is written in white on the blue background: the limit as x tends to +∞ of ln(x+1) − ln(x+2). The soft tone (#AFC0EE) draws a thin arrow for x → +∞. The amber accent is on the minus sign between the two ln terms.<br>**`lim_{x→+∞} [ln(x + 1) − ln(x + 2)]`** | <div dir="rtl">نِهَايَةُ لُوغَارِيتْم إِكْس زَائِد وَاحِدٍ، نَاقِص لُوغَارِيتْم إِكْس زَائِد اثْنَيْنِ، عِنْدَمَا إِكْس يَؤُولُ إِلَى زَائِد مَا لَا نِهَايَة.</div> | The limit of ln of (x plus one) minus ln of (x plus two), when x tends to plus infinity. | <div dir="rtl">ما هي هذه النهاية؟</div>What is this limit? |
| scene 3 | 4 | Three flat rounded option cards in dark blue with white text: a) 1, b) +∞, c) 0. No amber yet. The three cards are the same size.<br>**`أ) 1     ب) +∞     جـ) 0`** | <div dir="rtl">الخِيَارَاتُ: وَاحِدٌ، أَوْ زَائِدُ مَا لَا نِهَايَةٍ، أَوْ صِفْرٌ.</div> | The options: one, or plus infinity, or zero. | <div dir="rtl">ثلاثة خيارات</div>Three options |
| scene 4 | 8 | The two ln terms slide together into one ln of a fraction, drawn in white. The soft tone shows the arrow of the transformation. The amber accent is on the fraction bar. A small note, 'a > 0, b > 0', is in the soft tone.<br>**`ln a − ln b = ln(a/b)`** | <div dir="rtl">نَسْتَعْمِلُ قَاعِدَةَ الفَرْقِ، مِنْ أَجْلِ أَ وَ بِي مُوجَبَيْنِ: لُوغَارِيتْم أَ نَاقِص لُوغَارِيتْم بِي يُسَاوِي لُوغَارِيتْم أَ عَلَى بِي.</div> | We use the difference rule, for positive a and b: ln a minus ln b equals ln of a over b. | <div dir="rtl">قاعدة ln للفرق</div>The ln difference rule |
| scene 5 | 4 | The expression becomes ln((x+1)/(x+2)) in white. The amber accent is on the fraction (x+1)/(x+2).<br>**`ln((x + 1)/(x + 2))`** | <div dir="rtl">إِذَنْ هِيَ لُوغَارِيتْم إِكْس زَائِد وَاحِدٍ عَلَى إِكْس زَائِد اثْنَيْنِ.</div> | So it is ln of (x plus one) over (x plus two). | <div dir="rtl">نكتبها ln لخارج القسمة</div>Write it as ln of a quotient |
| scene 6 | 5.5 | The fraction (x+1)/(x+2) points with a soft-tone arrow to 1. Then ln 1 = 0 appears in white. The amber accent circles the final 0, and option c) lights up on the dark-blue card.<br>**`(x+1)/(x+2) → 1  ⇒  ln 1 = 0  ⇒  جـ) 0`** | <div dir="rtl">النِّسْبَةُ تَؤُولُ إِلَى وَاحِدٍ، وَلُوغَارِيتْم وَاحِدٍ يُسَاوِي صِفْرًا. الجَوَابُ: جِيم، صِفْر.</div> | The ratio tends to one, and ln of one equals zero. The answer: c, zero. | <div dir="rtl">الجواب: جـ) 0</div>Answer: c) 0 |
| end card | 3 | Maths-blue background, the word Fhemt in big white letters, and 'Google Play' below in the soft tone. The amber accent is under the word Fhemt.<br>**`Fhemt — Google Play`** | <div dir="rtl">فْهِمْتْ، عَلَى جُوجُل بْلَاي.</div> | Fhemt, on Google Play. | <div dir="rtl">فْهِمْتْ على Google Play</div>Fhemt on Google Play |

**End card:** Fhemt — Google Play — Fhemt, on Google Play.

**Sources:** `out/3004/chapter_02/practice.json#p_08`, `brain/math_ch02.json#skill_cards/M-EXP-09`

**Sympy check: ALL PASS** (5/5)
- PASS · Difference rule of ln for positive a and b: ln a − ln b = ln(a/b) · `log(a) - log(b)` = `log(a/b)` · exact (|diff| = 0)
- PASS · ln(x+1) − ln(x+2) = ln((x+1)/(x+2)) for positive x · `log(x + 1) - log(x + 2)` = `log((x + 1)/(x + 2))` · exact (|diff| = 0)
- PASS · The limit of (x+1)/(x+2) as x tends to +∞ is 1 · `limit((x + 1)/(x + 2), x, oo)` = `1` · exact (|diff| = 0)
- PASS · ln 1 = 0 · `log(1)` = `0` · exact (|diff| = 0)
- PASS · The limit of ln(x+1) − ln(x+2) as x tends to +∞ is 0 (answer c) · `limit(log(x + 1) - log(x + 2), x, oo)` = `0` · exact (|diff| = 0)

**Writer could not source (left out):** No claim about how many students get this question right or wrong (the pack has no such data), so none is made.; The pack gives no information about other questions in the app, so the end card only names Fhemt and Google Play.

---

## MKT-MISTAKE-MC-PHY-016 — The linear-decay trap in half-life

**فَخُّ التَّنَاقُصِ الخَطِّيِّ فِي نِصْفِ العُمْر**

- Type: **marketing_mistake** · subject phy · ids: `{"module": "3002", "batch": "phy_ch01", "misconception": "MC-PHY-016"}`
- Target length: 15-45 s · estimated from voice: **33 s** (76 Arabic words at 2.3 w/s) · scene timings add up to 37 s
- Tashkeel on voice lines: 100.0 % of words · voice lines Arabic-only: yes
- Cost of this script (batch): $0.0434 · tokens in 1319 + cache read 0 + cache write 6770, out 5703

**HOOK (first 3 s)** — Is the decay linear?

| # | s | on screen (visual) | voice ar | voice en | caption ar / en |
|---|---|---|---|---|---|
| hook | 3 | Maths-free Physics style: background #5B3FA0. A straight white diagonal line going down, with a big soft-lilac (#CBBDF0) question mark beside it. The amber #FFB703 accent sits on the question mark.<br>**`تناقص خطي؟`** | <div dir="rtl">هَلْ يَتَنَاقَصُ عَدَدُ الْأَنْوِيَةِ بِشَكْلٍ خَطِّيٍّ؟</div> | Does the number of nuclei decrease in a linear way? | <div dir="rtl">هل التناقص خطي؟</div>Is the decay linear? |
| scene 1 | 4 | The same straight white line, now crossed by a clear dark-lilac (#3A2869) band marked with an X and the word 'wrong'. The amber accent sits on the X.<br>**`✗ خطي`** | <div dir="rtl">هَذَا فَخٌّ كِلَاسِيكِيٌّ: مُعَامَلَةُ التَّنَاقُصِ كَأَنَّهُ مُتَنَاسِبٌ مَعَ الزَّمَنِ.</div> | This is a classic trap: treating the decay as if it were proportional to time. | <div dir="rtl">فخ كلاسيكي: التناقص ليس متناسبا مع الزمن</div>Classic trap: decay is not proportional to time |
| scene 2 | 7 | The straight line morphs into a white exponential decay curve. Soft-lilac vertical marks at t½, 2t½, 3t½; the height halves at each mark (arrows labelled ÷2). The amber accent sits on the first ÷2 arrow.<br>**`N = N₀ / 2ⁿ`** | <div dir="rtl">التَّنَاقُصُ أُسِّيٌّ. فِي كُلِّ نِصْفِ عُمْرٍ يُقْسَمُ الْعَدَدُ عَلَى اثْنَيْنِ.</div> | The decay is exponential. In each half-life the number is divided by two. | <div dir="rtl">كل نصف عمر: القسمة على 2</div>Each half-life: divide by 2 |
| scene 3 | 5 | Two white lines of text on the lilac-purple background: λ = 0,0693 per day and t½ = 0,693 / 0,0693 = 10 days. The amber accent sits on '10 days'.<br>**`t½ = 0,693 / 0,0693 = 10 jours`** | <div dir="rtl">مِثَالٌ: نِصْفُ الْعُمْرِ عَشَرَةُ أَيَّامٍ، وَعِنْدَنَا ثَمَانُمِائَةِ نَوَاةٍ. لِنَحْسُبْ بَعْدَ ثَلَاثِينَ يَوْمًا.</div> | Example: the half-life is ten days, and we have eight hundred nuclei. Let's compute after thirty days. | <div dir="rtl">t½ = 10 أيام، و800 نواة</div>t½ = 10 days, 800 nuclei |
| scene 4 | 7 | Three equal white blocks labelled t½ add up to 30 days. Below: 800 / 2³ = 100 in white, with the 100 filled in amber #FFB703 as the single accent.<br>**`30 = 3 t½ → 800 / 2³ = 100`** | <div dir="rtl">ثَلَاثُونَ يَوْمًا هِيَ ثَلَاثَةُ أَنْصَافِ أَعْمَارٍ. إِذَنْ يَبْقَى ثَمَانُمِائَةٍ عَلَى اثْنَيْنِ أُسْ ثَلَاثَةٍ، أَيْ مِائَةُ نَوَاةٍ.</div> | Thirty days is three half-lives. So eight hundred over two to the power three remains, that is one hundred nuclei. | <div dir="rtl">يبقى 800/2³ = 100 نواة</div>800/2³ = 100 nuclei remain |
| scene 5 | 7 | A simple white counter card: '34' large with the amber accent, under it two soft-lilac lines: 'scored questions, module 3002, 2008-2026' and '16 different years'. No other decoration.<br>**`34 · 16 · 2008-2026`** | <div dir="rtl">فِي فَهْرَسِنَا لِأَسْئِلَةِ الْبَاكَالُورْيَا الْحَقِيقِيَّةِ، أَرْبَعَةٌ وَثَلَاثُونَ سُؤَالًا مُنَقَّطًا تَسْتَعْمِلُ هَذِهِ الْمَهَارَةَ، فِي سِتَّ عَشْرَةَ سَنَةً مُخْتَلِفَةً.</div> | In our index of real bac questions, thirty-four scored questions use this skill, in sixteen different years. | <div dir="rtl">34 سؤالا منقطا في 16 سنة مختلفة</div>34 scored questions in 16 different years |
| end card | 4 | Purple background #5B3FA0, the word 'Fhemt' in white, 'Google Play' in soft lilac below; the amber accent underlines the word Fhemt.<br>**`Fhemt — Google Play`** | <div dir="rtl">جَرِّبُوا فِي فْهِمْتْ، عَلَى جُوجُل بْلَاي.</div> | Try it in Fhemt, on Google Play. | <div dir="rtl">فهمت — على Google Play</div>Fhemt — on Google Play |

**End card:** Fhemt — Google Play — Try it in Fhemt, on Google Play.

**Sources:** `MC-PHY-016`, `brain/phy_ch01.json#skill_cards/P-NUC-05`, `brain/phy/bac_steps.json#3002/count/P-NUC-05`, `out/3002/chapter_01/source.json#chapter.title`

**Sympy check: ALL PASS** (3/3)
- PASS · t½ = 0.693 / 0.0693 = 10 days · `Rational(693,1000)/Rational(693,10000)` = `10` · exact (|diff| = 0)
- PASS · 30 days = 3 half-lives when t½ = 10 days · `30/10` = `3` · exact (|diff| = 0)
- PASS · After 3 half-lives, 800 nuclei become 800/2^3 = 100 · `800/2**3` = `100` · exact (|diff| = 0)

**Writer could not source (left out):** No number is given in the pack for what the wrong linear reasoning would produce in the example, so none is shown.; No data on how many students make this mistake, so it is only called a classic trap.
