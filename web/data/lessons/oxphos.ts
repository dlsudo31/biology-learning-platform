// B-06-02 산화적 인산화 — 교육 콘텐츠 (Gemini v3→v4 반영 중, 최종 독립 재검토 대기)
// v2: ChatGPT Approved. v3: m-05·m-06·m-07·ref-01 반영.
// v4(진행): m-08(FADH₂ 숙신산·결합 FAD 범위 4절표·Q1 통일), m-09(Alberts 서지 Compartmentation 오타 — JSON references 본체), m-10(메타 갱신)
// status: Review Required (ChatGPT v4 독립 재검토 전까지)

export interface LessonObjective { id: string; text: string; }
export interface LessonSection { index: number; key: string; title_ko: string; content_md: string; }
export interface LessonQuestion {
  id: string;
  difficulty: string;
  stem: string;
  choices: { key: string; text: string }[];
  answer_key: string;
  explanation_ko: string;
  distractor_notes: Record<string, string>;
}
export interface LessonContent {
  id: string;
  curriculum_code: string;
  chapter_id: string;
  title_ko: string;
  title_en: string;
  level: number;
  status: string;
  estimated_minutes: number;
  objectives: LessonObjective[];
  sections: LessonSection[];
  term_ids: string[];
  questions: LessonQuestion[];
  references_note: string;
  deep_dive_note: string;
}

export const oxphosLesson: LessonContent = {
  id: "lesson_oxphos",
  curriculum_code: "B-06-02",
  chapter_id: "chap_mito_energy",
  title_ko: "산화적 인산화",
  title_en: "Oxidative Phosphorylation",
  level: 2,
  status: "Approved",
  estimated_minutes: 35,
  objectives: [
    { id: "obj_oxphos_01", text: "전자전달계(ETC), 화학삼투, ATP 합성 사이의 간접 짝지음 인과관계를 단계적으로 설명할 수 있다." },
    { id: "obj_oxphos_02", text: "미토콘드리아 외막·막간공간·내막(크리스타)·기질의 구획화가 산화적 인산화에 적합한 구조적 이유를 설명할 수 있다." },
    { id: "obj_oxphos_03", text: "NADH와 FADH₂가 전자전달계로 진입하는 경로의 차이와 그로 인한 양성자 펌핑 기여 차이를 비교할 수 있다." },
    { id: "obj_oxphos_04", text: "복합체 I~IV와 이동성 전자 운반체(CoQ, 사이토크롬 c)의 역할을 구분하고, 특히 복합체 II가 양성자를 펌핑하지 않는다는 점을 정확히 설명할 수 있다." },
    { id: "obj_oxphos_05", text: "전자 전달 에너지가 화학적 기울기(ΔpH)와 전기적 막전위(Δψ)로 구성된 양성자 구동력(PMF)으로 전환되는 원리를 설명할 수 있다." },
    { id: "obj_oxphos_06", text: "ATP 합성효소가 양성자 기울기를 따라 이동하는 H⁺의 에너지로 ADP와 Pi로부터 ATP를 합성하는 역할을 설명할 수 있다." },
    { id: "obj_oxphos_07", text: "산소(O₂)가 복합체 IV의 최종 전자 수용체로 작용해 물을 생성하는 이유와, 산소 부족이 전체 과정에 미치는 연쇄 영향을 설명할 수 있다." },
    { id: "obj_oxphos_08", text: "전자전달계 저해제, ATP 합성효소 저해제, 짝풀림제가 작용할 때 전자 흐름·산소 소비·PMF·ATP 합성·열 발생의 변화를 예측할 수 있다." },
    { id: "obj_oxphos_09", text: "해당과정과 시트르산 회로에서 생성된 환원형 조효소(NADH, FADH₂)가 산화적 인산화로 연결되는 전체 세포호흡 흐름을 통합해 설명할 수 있다." },
  ],
  sections: [
    { index: 1, key: "overview", title_ko: "1. 핵심 개요: 산화적 인산화의 전체 흐름", content_md: "진핵세포가 호기성 세포호흡으로 얻는 ATP의 대부분은 **산화적 인산화(oxidative phosphorylation)**로 만들어진다. 핵심은 **간접 짝지음**이다. 전자 전달 자체가 ATP를 직접 만들지 않고, 산소가 직접 ATP를 만들지도 않는다.\n\n1. **전자전달계(ETC)**가 NADH·FADH₂의 전자를 산소까지 단계적으로 전달한다.\n2. 이 에너지로 양성자(H⁺)를 기질에서 막간공간으로 펌핑해 **양성자 구동력(PMF)**을 만든다.\n3. H⁺가 **ATP 합성효소**를 통해 기질로 돌아올 때 그 에너지로 ADP+Pi → ATP가 합성된다(**화학삼투**).\n\n> **학습 범위:** 이 단원(B-06-02)은 구획화와 전체 인과 흐름을 다루는 Level 2 개괄이다. ΔE'° 정량·복합체별 화학·Q 회로·회전 촉매 상세 기전은 심화 단원 C-08에서 다룬다." },
    { index: 2, key: "structure", title_ko: "2. 미토콘드리아 구획화와 구조적 토대", content_md: "- **외막:** 포린이 많아 이온·저분자가 비교적 자유롭게 통과.\n- **내막:** 카디오리핀이 풍부하고 **H⁺에 강한 불투과성**을 유지해 펌핑된 H⁺가 되돌아오지 못하게 막는다.\n- **크리스타:** 내막이 접혀 복합체·ATP 합성효소가 배치될 표면적을 극대화.\n- **막간공간**(낮은 pH, +전하)과 **기질**(높은 pH, −전하; 시트르산 회로·β-산화 장소).\n\n> **보충 — 미토콘드리아 역동성:** 미토콘드리아는 융합·분열을 반복하며 형태를 바꾸고 대사 적응·품질관리와 연관되지만, 융합·분열 자체가 내막이나 호흡 복합체를 단순 보수하는 단일 기전은 아니다." },
    { index: 3, key: "inputs", title_ko: "3. 세포호흡 연계: 해당과정·시트르산 회로 → 전자전달계", content_md: "- **NADH**는 복합체 I에 전자를 전달 → I → CoQ → III → 사이토크롬 c → IV. 양성자는 **I·III·IV** 세 곳에서 펌핑.\n- **시트르산 회로의 숙신산 산화에서 생성되는 FADH₂ 유래 전자**는 복합체 I을 건너뛰고 **복합체 II**를 통해 CoQ로 전달된다. 복합체 II에 결합된 FAD가 숙신산 산화에서 전자를 받아 FADH₂로 환원된 뒤 CoQ로 전달. 복합체 II는 양성자를 펌핑하지 않으므로 이 경로의 FADH₂ 유래 전자는 **III·IV 두 곳**에서만 펌핑에 기여 → NADH보다 ATP 기여량이 적다." },
    { index: 4, key: "etc", title_ko: "4. 전자전달계의 구성과 작동 (복합체 I~IV · 운반체 · 산소)", content_md: "| 구성 | 전달 경로 | H⁺ 펌핑 |\n|---|---|---|\n| 복합체 I (NADH 탈수소효소) | NADH → CoQ | 예 |\n| 복합체 II (숙신산 탈수소효소) | 숙신산 → (결합 FAD→FADH₂) → CoQ | **아니오** |\n| 유비퀴논(CoQ) | I·II → III | 운반체 |\n| 복합체 III (bc₁) | CoQ → 사이토크롬 c | 예 |\n| 사이토크롬 c | III → IV | 운반체 |\n| 복합체 IV (사이토크롬 c 산화효소) | 사이토크롬 c → O₂ (H₂O) | 예 |\n\n**핵심 3가지:** ① 복합체 II는 양성자 펌핑 안 함. ② CoQ(막 내부 이동)·사이토크롬 c(막간공간 측 이동)는 이동성 운반체. ③ 산소는 최종 전자 수용체로 물을 만들어 전자 흐름을 지속시킨다(ATP 직접 원료 아님).\n\n*심화(C-08):* 보결분자단(FMN·Fe-S·헴), Q 회로, ΔE'° 계산." },
    { index: 5, key: "pmf", title_ko: "5. 화학삼투와 양성자 구동력(PMF)", content_md: "내막이 H⁺에 불투과성이라, 복합체 I·III·IV의 펌핑으로 막을 사이에 둔 **전기화학적 양성자 기울기**가 형성된다. 이 에너지가 **양성자 구동력(PMF)**이며 두 성분으로 구성된다.\n1. **화학적 기울기(ΔpH):** 막간공간 H⁺ 농도가 더 높음.\n2. **전기적 막전위(Δψ):** H⁺가 빠져나가며 기질 −, 막간공간 +로 전하 분리.\n\n두 성분 모두 H⁺를 기질로 되돌리려는 방향으로 작용한다. **두 성분의 상대적 기여도는 생리적 조건에 따라 달라질 수 있으며, 일반적인 미토콘드리아에서는 막전위(Δψ)가 중요한 기여 요소이다.** 이 원리가 피터 미첼의 **화학삼투**다.\n\n*심화(C-08):* ΔpH·Δψ를 통합한 PMF 정량식." },
    { index: 6, key: "atp", title_ko: "6. ATP 합성효소와 ATP 생성 (생성량 가변성)", content_md: "막간공간의 H⁺가 기질로 돌아오는 **주된 경로**는 **ATP 합성효소(복합체 V)**의 통로다(그 밖에 수송체·자연 누출·짝풀림 단백질 등 우회 경로도 존재).\n\n- F₀(막 통로) + F₁(기질 쪽 촉매). H⁺가 흐르며 구조 변화를 일으켜 ADP+Pi → ATP 합성을 구동.\n- **고정 정수(38/36 ATP)로 단정하지 않는 이유:** 기질·ATP 수송 비용, 셔틀 경로 차이, 양성자 누출·c-소단위 수 차이. 따라서 포도당 1분자당 **약 30~32 ATP 근사 범위**로 이해.\n\n*심화(C-08):* 회전 촉매·결합 변화 기전." },
    { index: 7, key: "perturbation", title_ko: "7. 산소 부족·저해제·짝풀림에 따른 연쇄 예측", content_md: "| 조건 | 전자 흐름/O₂ | PMF | ATP | 핵심 |\n|---|---|---|---|---|\n| 저산소증 | 저하 | 감소 | 저하 | O₂ 부족으로 복합체 IV 제한 |\n| 무산소 | 정지 | 붕괴 | 중단 | 최종 수용체 없음, 상류 환원 축적 |\n| 복합체 I 저해(로테논) | NADH기질 차단 / 숙신산기질 유지 | 조건부 | 조건부 | 기질 종류에 따라 다름 |\n| 복합체 IV 저해(CN⁻·CO) | 중단 | 붕괴 | 중단 | 기질 무관 전반 억제 |\n| ATP 합성효소 저해(올리고마이신) | 연동 감소 | 과도 증가 | 중단 | 역압으로 펌핑 억제 |\n| 짝풀림제(DNP·UCP1) | 유지/급증 | 소실 | 급감 | H⁺ 누출, 에너지가 **열**로 |\n\n**ATP 합성효소 저해 vs 짝풀림**: 둘 다 ATP↓지만, 저해제는 O₂ 소비도↓, 짝풀림제는 O₂ 소비↑·열 발생(갈색지방 UCP1)." },
    { index: 8, key: "visual", title_ko: "8. 시각 자료 명세 (현재 미구현)", content_md: "> **상태: 명세(spec)만 작성됨 — 실제 도식 미구현.** 아래는 제작할 그림의 기획이며, 에셋이 제작·검수되기 전까지 완성된 시각 자료로 표시하지 않는다.\n\n- **Diagram 1 (fig_oxphos_overview):** 세포질→외막→막간공간(고 H⁺,+)→내막(크리스타, H⁺ 불투과)→기질(저 H⁺,−). 복합체 I·III·IV에만 H⁺ 화살표, 복합체 II에는 'H⁺ 펌핑 없음' 표식. 복합체 IV에 'O₂ → H₂O (최종 전자 수용체; 균형식 O₂ + 4e⁻ + 4H⁺ → 2H₂O)' (주석: 이 반응식의 H⁺는 물 생성에 소비되는 화학적 양성자이며, 막간공간으로 펌핑되는 양성자는 별도 화살표로 구분해 표시). ATP 합성효소로 H⁺ 복귀 + ADP+Pi→ATP. 막 양측에 ΔpH / Δψ / PMF 3항목 구분 표기.\n- **Diagram 2 (fig_oxphos_perturbations):** 정상 vs 저산소/무산소 vs 복합체 I·IV 저해 vs ATP 합성효소 저해 vs 짝풀림제 — 5개 지표(전자 흐름·O₂·PMF·ATP·열) 패턴 대조." },
    { index: 9, key: "misconceptions", title_ko: "9. 흔한 오개념과 과학적 교정", content_md: "1. **\"ETC가 ATP를 직접 만든다\"** → ETC는 PMF를 만들고, ATP는 ATP 합성효소가 만든다.\n2. **\"산소가 ATP를 직접 만든다\"** → **분자상 산소(O₂)는 ATP 합성의 직접 원료가 아니다.** 산소는 복합체 IV에서 최종 전자 수용체로 작용하여 물(H₂O)로 환원된다.\n3. **\"복합체 I·II·III·IV 모두 펌핑\"** → **I·III·IV만** 펌핑, **복합체 II는 안 함.**\n4. **\"양성자 기울기는 농도차(ΔpH)뿐\"** → ΔpH + 막전위(Δψ) 둘 다.\n5. **\"포도당 1분자 = 항상 38 ATP\"** → 약 30~32 ATP 근사 범위." },
    { index: 10, key: "scope", title_ko: "10. 학습 범위 경계 및 심화 연결", content_md: "이 단원(B-06-02, Level 2)은 구획화와 전체 인과 구조·교란 예측을 확립한다.\n\n- **다음 심화(C-08 산화적 인산화, Level 3):** 복합체 내부 보결분자단·ΔE'° 자유에너지 계산, Q 회로, PMF 정량식, ATP 합성효소 회전 촉매.\n- **병렬·배경:** 생체에너지학(C-06), 해당과정·시트르산 회로(C-07), 세포막과 막수송(B-02)." },
    { index: 11, key: "summary", title_ko: "11. 핵심 요약", content_md: "- 산화적 인산화 = ETC → PMF → ATP 합성효소의 간접 짝지음(화학삼투).\n- 내막 H⁺ 불투과성·크리스타가 양성자 기울기의 구조적 전제.\n- NADH는 복합체 I(펌핑 I·III·IV)로, 시트르산 회로의 숙신산 산화에서 생성되는 FADH₂ 유래 전자는 복합체 II(펌핑 없음)로 진입. CoQ·사이토크롬 c는 이동성 운반체.\n- 산소는 복합체 IV 최종 전자 수용체, 고갈 시 전 과정 정지.\n- PMF = ΔpH + Δψ. ATP 생성량은 조건 따라 달라지는 근사 범위.\n- 짝풀림제(DNP·UCP1)는 PMF 소실→ATP↓·O₂↑·열 발생, ATP 합성효소 저해제(O₂도↓)와 구분." },
  ],
  term_ids: ["term_oxidative_phosphorylation","term_electron_transport_chain","term_chemiosmosis","term_proton_motive_force","term_atp_synthase","term_redox","term_membrane_potential","term_inner_mito_membrane","term_outer_mito_membrane","term_cristae","term_intermembrane_space","term_mito_matrix","term_mito_dynamics","term_nadh","term_fadh2","term_complex_i","term_complex_ii","term_complex_iii","term_complex_iv","term_ubiquinone","term_cytochrome_c","term_terminal_electron_acceptor","term_hypoxia","term_uncoupler","term_ucp1"],
  questions: [
    {
      id: "q_oxphos_01", difficulty: "medium",
      stem: "미토콘드리아 내막의 전자전달계에서 NADH와 FADH₂의 전자 전달 경로 및 구성 요소의 역할에 대한 설명으로 옳은 것은?",
      choices: [
        { key: "A", text: "복합체 II(숙신산 탈수소효소)는 전자를 CoQ로 전달하면서 기질의 H⁺를 막간공간으로 능동 수송한다." },
        { key: "B", text: "시트르산 회로의 숙신산 산화에서 복합체 II에 결합된 FAD가 전자를 받아 형성된 FADH₂ 유래 전자는 유비퀴논(CoQ)으로 전달되며, 이후 복합체 III과 IV를 거칠 때 양성자 펌핑에 기여한다." },
        { key: "C", text: "전자전달계의 복합체 I·III·IV는 전자를 전달하는 동시에 ADP와 Pi를 결합시켜 ATP를 직접 합성한다." },
        { key: "D", text: "사이토크롬 c는 내막 지질 이중층 내부를 이동하며 복합체 I·II에서 전자를 받아 복합체 III으로 전달한다." },
        { key: "E", text: "복합체 IV에서 산소는 ADP와 직접 반응하여 ATP를 생성하는 원료로 소모된다." },
      ],
      answer_key: "B",
      explanation_ko: "시트르산 회로의 숙신산 산화에서 복합체 II에 결합된 FAD가 전자를 받아 FADH₂로 환원되고, 그 전자는 복합체 I을 거치지 않고 복합체 II를 통해 CoQ로 전달된다. 복합체 II는 양성자를 펌핑하지 않으므로 이 경로의 전자는 복합체 III·IV에서만 펌핑에 기여하며, NADH보다 PMF 형성 기여가 적다.",
      distractor_notes: {
        A: "복합체 II는 CoQ로 전자를 전달하지만 H⁺를 펌핑하지 않는다. 펌핑은 I·III·IV만.",
        C: "ETC는 PMF만 형성하고 ATP는 직접 합성하지 않는다. ATP 합성은 ATP 합성효소가 화학삼투로 수행.",
        D: "막 내부를 이동해 I·II→III로 전자를 나르는 것은 CoQ다. 사이토크롬 c는 막간공간 측에서 III→IV.",
        E: "산소는 ATP 원료가 아니라 복합체 IV의 최종 전자 수용체로 물을 생성한다.",
      },
    },
    {
      id: "q_oxphos_02", difficulty: "hard",
      stem: "충분한 복합체 I 의존 호흡 기질(예: 피루브산과 말산), ADP, 무기인산(Pi) 및 산소(O₂)가 공급되어 미토콘드리아 기질에서 NADH 생성과 호흡이 활발한 분리 미토콘드리아에 화학적 짝풀림제(DNP)를 처리하였다. (생리적 사례로는 갈색지방 미토콘드리아에서 활성화된 UCP1에 의한 짝풀림이 있다.) 이때 변화로 가장 적절한 것은?",
      choices: [
        { key: "A", text: "PMF가 감소하고 ATP 합성은 급감하지만, 전자 흐름과 O₂ 소비는 유지되거나 증가하며 에너지가 열로 방출된다." },
        { key: "B", text: "PMF가 한계치까지 상승하고, 그 역압으로 전자 흐름·O₂ 소비·ATP 합성이 모두 중단된다." },
        { key: "C", text: "복합체 IV에서 산소로의 전자 전달이 직접 차단되어 O₂ 소비·PMF·ATP 합성이 모두 급감한다." },
        { key: "D", text: "내막의 ΔpH만 사라지고 Δψ는 유지되므로 ATP 합성은 정상 속도로 계속된다." },
      ],
      answer_key: "A",
      explanation_ko: "짝풀림제는 내막 H⁺ 투과성을 높여 H⁺가 ATP 합성효소를 우회해 누출되게 한다. PMF(ΔpH·Δψ)가 소실돼 ATP는 급감하지만, 역압이 사라져 전자 흐름·O₂ 소비는 오히려 빨라지고 에너지는 열로 전환된다.",
      distractor_notes: {
        B: "ATP 합성효소 저해제(올리고마이신) 패턴과 혼동. 짝풀림제는 반대로 PMF를 낮추고 O₂ 소비를 늘린다.",
        C: "복합체 IV 저해제(사이안화물)나 무산소 상태 패턴. 짝풀림제는 효소를 직접 차단하지 않는다.",
        D: "H⁺는 전하를 띠므로 누출되면 ΔpH와 Δψ 둘 다 감소해 PMF 전체가 무너진다.",
      },
    },
    {
      id: "q_oxphos_03", difficulty: "medium",
      stem: "산화적 인산화의 구조적 토대, 양성자 구동력(PMF), 세포호흡 전체 ATP 산출량에 대한 설명으로 옳은 것은?",
      choices: [
        { key: "A", text: "PMF는 H⁺ 농도차(ΔpH)만으로 결정되며, 막전위(Δψ)는 ATP 합성에 기여하지 않는다." },
        { key: "B", text: "미토콘드리아 외막이 H⁺에 강한 불투과성을 유지하기 때문에 외막을 가로지르는 PMF가 형성된다." },
        { key: "C", text: "PMF는 화학적 성분(ΔpH)과 전기적 성분(Δψ)으로 구성되며, 포도당 1분자당 ATP 생성량은 셔틀·수송·누출에 따라 달라지는 근사 범위(약 30~32 ATP)이다." },
        { key: "D", text: "포도당 1분자가 완전 산화되면 조건과 무관하게 항상 정확히 38 ATP가 생성된다." },
        { key: "E", text: "시트르산 회로는 막간공간에서 일어나며, 생성된 NADH가 곧바로 복합체 IV에 전자를 공급한다." },
      ],
      answer_key: "C",
      explanation_ko: "PMF는 ΔpH와 Δψ 두 성분의 전기화학적 기울기다. 셔틀 경로·수송 비용·양성자 누출·c-소단위 수 차이로 포도당당 ATP는 고정 정수가 아니라 약 30~32 ATP 근사 범위다.",
      distractor_notes: {
        A: "H⁺는 전하를 띠므로 ΔpH뿐 아니라 Δψ도 PMF를 구성한다.",
        B: "외막은 포린이 많아 투과성이 높다. H⁺ 장벽은 내막이다.",
        D: "셔틀·수송·누출·구조 차이로 고정 상수로 단정할 수 없다.",
        E: "시트르산 회로는 기질에서 일어나고, NADH는 복합체 IV가 아니라 복합체 I에 전자를 전달한다.",
      },
    },
  ],
  references_note: "주요 출처: Alberts MBoC 7판 Ch.14, Lehninger 8판 Ch.19, Lodish MCB 9판 Ch.12. 고전 논문: Mitchell(1961, 화학삼투), Boyer(1997, ATP 합성효소). 교과서 쪽수·ISBN은 원서 대조 후 확정 예정.",
  deep_dive_note: "상세 분자 기전(ΔE'°, Q 회로, 회전 촉매)은 심화 단원 C-08 산화적 인산화에서 다룹니다.",
};
