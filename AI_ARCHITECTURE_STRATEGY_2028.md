# Chiến lược kiến trúc AI 2028

**Bản đề xuất 0.10 · Cập nhật 14/12/2026 · Nguồn kiểm tra đến 19/11/2026**

## Mục lục

- [I. Định hướng chiến lược](#i-dinh-huong-chien-luoc)
- [II. Mục tiêu chiến lược](#ii-muc-tieu-chien-luoc)
- [III. Kiến trúc đích](#iii-kien-truc-dich)
- [IV. Lộ trình thực thi](#iv-lo-trinh-thuc-thi)
- [V. Quản trị chiến lược](#v-quan-tri-chien-luoc)
- [Phụ lục kỹ thuật](#phu-luc-ky-thuat)

<a id="i-dinh-huong-chien-luoc"></a>

## I. Định hướng chiến lược

### 1. Tôn chỉ — North Star

> Make humans more intelligent through AI, not merely make AI more intelligent.

AI phải giúp con người phát triển kiến thức, tư duy, phán đoán, sáng tạo và khả năng giải quyết vấn đề độc lập. Năng suất và tự động hóa là phương tiện, không phải đích cuối. Không đồng nhất năng lực thực hiện khi có AI với năng lực duy trì khi không có AI.

### 2. Định hướng và phạm vi chiến lược

Xây dựng và ứng dụng AI nhằm nâng cao năng lực trí tuệ của con người, tập trung vào khả năng học hỏi, tư duy, sáng tạo, ra quyết định và giải quyết vấn đề độc lập.

Lấy lĩnh vực phát triển phần mềm làm môi trường ứng dụng và kiểm chứng ban đầu. Ưu tiên những giải pháp AI mang lại giá trị thực tế, giúp con người phát triển năng lực lâu dài, đồng thời nâng cao hiệu quả công việc.

Việc lựa chọn công nghệ, thiết kế kiến trúc và đầu tư phát triển phải dựa trên mức độ đóng góp vào các mục tiêu chiến lược, được kiểm chứng bằng kết quả thực tế trước khi mở rộng phạm vi ứng dụng.

### 3. Nguyên tắc chiến lược

| ID | Nguyên tắc |
| --- | --- |
| SP-01 | Human-centric — Lấy con người làm trung tâm. |
| SP-02 | Capability-first — Ưu tiên năng lực lâu dài; phân biệt automation, augmentation và capability growth. |
| SP-03 | Human autonomy — Người dùng lựa chọn mức hỗ trợ, kiểm chứng, điều chỉnh hoặc từ chối AI. |
| SP-04 | Evidence-driven — Quyết định dựa trên baseline và bằng chứng độc lập. |
| SP-05 | Simplicity-first — Ưu tiên giải pháp đơn giản nhất đạt mục tiêu. |
| SP-06 | Responsible AI — Bảo vệ quyền, dữ liệu và an toàn; không dùng hồ sơ năng lực để xếp hạng nhân sự hay đánh giá IQ. |

Ba cấp giá trị: automation giải phóng thời gian; augmentation nâng chất lượng thực hiện cùng AI; capability growth phát triển năng lực bền vững và chuyển giao sang vấn đề mới. Với công việc cần học hỏi hoặc ra quyết định, AI hỗ trợ hiểu vấn đề, phân tích lựa chọn và tự giải quyết thay vì chỉ cung cấp đáp án.

<a id="ii-muc-tieu-chien-luoc"></a>

## II. Mục tiêu chiến lược

### 4. Mục tiêu chiến lược 2028

| Mục tiêu đến cuối 2028 | Kết quả cần chứng minh |
| --- | --- |
| O28-01 · Nâng cao kiến thức và khả năng học hỏi | Con người hiểu vấn đề sâu hơn, kiểm chứng được nguồn, ghi nhớ kiến thức và vận dụng vào tình huống mới. Đo bằng bài kiểm tra trước/sau, retention và transfer. |
| O28-02 · Phát triển tư duy và khả năng giải quyết vấn đề độc lập | Con người phân tích vấn đề, phản biện giả định và giải quyết tác vụ mới với ít trợ giúp hơn. Đo chất lượng lập luận và kết quả thực hiện độc lập. |
| O28-03 · Nâng cao chất lượng quyết định và sáng tạo | Con người tạo ra nhiều phương án phù hợp, cân nhắc trade-off, phát hiện đề xuất sai và giải thích quyết định. Đo bằng rubric độc lập, chất lượng quyết định và tính khả thi của phương án. |
| O28-04 · Giải phóng thời gian và duy trì quyền chủ động | Tự động hóa công việc lặp lại để dành thời gian cho hoạt động có giá trị trí tuệ cao hơn. Đo thời gian tiết kiệm, chất lượng công việc và mức độ duy trì kỹ năng thiết yếu; con người có quyền kiểm tra, điều chỉnh hoặc từ chối AI. |

Bốn mục tiêu hướng đến sự phát triển năng lực trí tuệ, hiệu quả công việc và quyền chủ động của con người. Mọi giải pháp AI được đánh giá dựa trên mức độ đóng góp vào các mục tiêu này.

### 5. Danh mục use case

| ID / Ưu tiên | Use case | Mục tiêu | Ứng dụng ban đầu trong phát triển phần mềm | Kết quả cần chứng minh |
| --- | --- | --- | --- | --- |
| UC-01 / 1 | Học hỏi và phát triển kiến thức | O28-01 | Tra cứu tài liệu có trích dẫn, giải thích kiến thức kỹ thuật, đặt câu hỏi và luyện tập theo nhu cầu. | Hiểu đúng, ghi nhớ và vận dụng kiến thức vào tình huống mới; so sánh với tra cứu thủ công và trả lời trực tiếp. |
| UC-02 / 2 | Phát triển tư duy và giải quyết vấn đề | O28-02 | Phân tích lỗi, phân rã bài toán, phản biện giả định và gợi ý từng bước khi cần. | Chất lượng lập luận và khả năng tự giải quyết bài toán mới được cải thiện; đo bằng bài độc lập trước/sau và kiểm tra trễ. |
| UC-03 / 3 | Hỗ trợ phân tích và ra quyết định | O28-03 | So sánh phương án kiến trúc, đánh giá rủi ro, kiểm chứng bằng chứng và giải thích trade-off. Thử nghiệm bổ sung tồn kho có kiểm soát là ví dụ mở rộng. [S08] | Quyết định chính xác hơn, phát hiện đề xuất sai, giải thích được lựa chọn; người có thẩm quyền phê duyệt hành động nghiệp vụ. |
| UC-04 / 4 | Hỗ trợ sáng tạo và đổi mới | O28-03 | Khám phá phương án thiết kế, đề xuất ý tưởng sản phẩm và xây dựng nguyên mẫu để kiểm chứng giả thuyết. | Tăng chất lượng, tính đa dạng và tính khả thi của phương án; con người lựa chọn và phát triển ý tưởng. |
| UC-05 / 5 | Tự động hóa công việc lặp lại | O28-04 | Soạn nháp tài liệu, tổng hợp báo cáo và thực hiện workflow có giới hạn quyền. | Tiết kiệm thời gian so với quy trình hiện tại, duy trì chất lượng và kỹ năng thiết yếu; con người kiểm tra, điều chỉnh hoặc từ chối kết quả. |

Triển khai ban đầu kết hợp use case 1 và 2 trên cùng pilot tra cứu tài liệu có trích dẫn và hỗ trợ học tập. Chủ sở hữu dữ liệu phê duyệt tài liệu và quyền truy cập; duy trì phương án tra cứu thủ công và quyền lựa chọn mức hỗ trợ. Đánh giá năng lực độc lập, hiệu quả tác vụ, chi phí và an toàn trước khi mở rộng. Use case 3–5 được thử nghiệm theo nhu cầu và bằng chứng từ pilot; workflow gọi công cụ bắt đầu trong sandbox chỉ đọc, hành động ghi cần quyết định riêng về quyền, phê duyệt, idempotency và phục hồi.

### 6. Kịch bản 2028

Các kịch bản được xây dựng dựa trên sự phát triển của công nghệ AI, khả năng ứng dụng thực tế và mức độ cải thiện năng lực trí tuệ của con người.

| Kịch bản | Giả định | Định hướng hành động |
| --- | --- | --- |
| **Cơ sở** | Công nghệ AI tiếp tục phát triển. Con người cải thiện khả năng học hỏi, tư duy và hiệu quả công việc khi sử dụng AI. | Chuẩn hóa và mở rộng các giải pháp đã chứng minh được hiệu quả. Tập trung phát triển năng lực lâu dài và khả năng giải quyết vấn đề độc lập. |
| **Tăng tốc** | AI có bước tiến lớn về khả năng suy luận, hiểu ngữ cảnh và thực hiện nhiệm vụ. Con người có thể giải quyết những vấn đề phức tạp hơn với sự hỗ trợ của AI. | Mở rộng ứng dụng vào phân tích, ra quyết định, sáng tạo và đổi mới. Khai thác năng lực AI để nâng cao giới hạn trí tuệ và khả năng giải quyết vấn đề của con người. |
| **Hạn chế** | Công nghệ, chi phí, dữ liệu hoặc khả năng ứng dụng chưa đáp ứng kỳ vọng. Việc sử dụng AI có nguy cơ làm gia tăng sự phụ thuộc hoặc suy giảm kỹ năng. | Tập trung vào những ứng dụng có giá trị đã được chứng minh. Điều chỉnh mức độ hỗ trợ của AI để duy trì và phát triển năng lực độc lập của con người. |

Trong mọi kịch bản, sự phát triển năng lực trí tuệ của con người là tiêu chí trung tâm để lựa chọn công nghệ, thiết kế giải pháp và quyết định đầu tư.

Nhận diện kịch bản theo kết quả pilot, năng lực độc lập, chất lượng, chi phí và an toàn: cơ sở khi đạt gate đã chốt; tăng tốc khi vượt mục tiêu và có nguồn lực mở rộng; hạn chế khi không đạt gate hoặc có dấu hiệu suy giảm kỹ năng. Ngưỡng cụ thể được chốt trước thử nghiệm.

### 7. Tiêu chí đo lường thành công

| KPI | Mục tiêu | Phương pháp đo đề xuất |
| --- | --- | --- |
| Human Capability Gain | O28-02 | Chênh lệch điểm rubric trước/sau không AI, trừ chênh lệch đối chứng khi khả thi. |
| Knowledge Retention | O28-01 | Điểm bài tương đương không AI sau 2–4 tuần. |
| Independent Problem Solving | O28-02 | Tỷ lệ giải đúng tác vụ mới không AI và chất lượng giải thích. |
| Decision Quality | O28-03 | Điểm quyết định theo rubric độc lập; tỷ lệ phát hiện đề xuất sai. |
| Knowledge Transfer | O28-01 | Điểm giải quyết tình huống mới chưa xuất hiện trong huấn luyện. |
| Creativity | O28-03 | Độ đa dạng, tính phù hợp và khả thi của phương án theo rubric người chấm. |
| AI Dependency | O28-04 | Mức thay đổi hiệu suất độc lập và mức trợ giúp cần thiết trên tác vụ tương đương; không dùng số lượt AI đơn thuần. |
| Time Saved | O28-04 | Chênh lệch thời gian đầu cuối trên tác vụ tương đương, gồm review và làm lại, với chất lượng không giảm. |
| Skill Retention | O28-04 | Kết quả thực hiện kỹ năng thiết yếu không AI trước/sau và sau khoảng trễ. |

QA chốt ngưỡng, cỡ mẫu và thời điểm đo trước thử nghiệm; dùng bài tương đương, phân nhóm theo baseline, đối chứng ngẫu nhiên khi khả thi, chấm mù khi phù hợp, báo cáo độ bất định và tỷ lệ bỏ cuộc. Không tuyên bố tăng IQ hoặc quan hệ nhân quả nếu thiết kế không hỗ trợ. Chỉ mở rộng tính năng phát triển năng lực khi đạt mức cải thiện độc lập đã chốt, không suy giảm kỹ năng thiết yếu, và đạt gate an toàn/chi phí. Nếu thiếu bằng chứng, tiếp tục thử có giới hạn hoặc dừng. Với automation thuần túy, đo giá trị thời gian và kiểm tra không suy giảm kỹ năng thiết yếu thay vì yêu cầu tăng điểm học tập.

<a id="iii-kien-truc-dich"></a>

## III. Kiến trúc đích

### 8. Human Intelligence Augmentation Architecture

Kiến trúc lấy năng lực trí tuệ con người làm trung tâm. Các năng lực AI hỗ trợ học hỏi, tư duy, ra quyết định, sáng tạo và tự động hóa công việc lặp lại; công nghệ được lựa chọn dựa trên kết quả đối với con người.

```mermaid
flowchart TD
 H["Human Intelligence: kiến thức, tư duy, sáng tạo, phán đoán"]
 I["Human–AI Interaction: lựa chọn, kiểm chứng, phản hồi"]
 H <--> I
 I <--> L["Learning Intelligence"]
 I <--> R["Reasoning Intelligence"]
 I <--> D["Decision Intelligence"]
 I <--> C["Creative Intelligence"]
 I <--> A["Intelligent Automation"]
 L --> F["AI Technology Foundation: Models, RAG, Memory, Agents, Context, Tools"]
 R --> F
 D --> F
 C --> F
 A --> F
 G["Security, Governance & Evaluation"] -.-> I
 G -.-> F
```

Các khối là năng lực logic, không nhất thiết là dịch vụ độc lập. An toàn, quản trị và đánh giá áp dụng xuyên suốt. Con người kiểm soát mức hỗ trợ và các quyết định thuộc trách nhiệm của mình.

### 9. Các quyết định kiến trúc chiến lược

| ADR | Quyết định đề xuất | Mục tiêu | Điều kiện kiểm chứng |
| --- | --- | --- | --- |
| ADR-01 · Human Intelligence Augmentation | Cung cấp chế độ trả lời, gợi ý và phản biện theo lựa chọn của con người; đo năng lực độc lập và hiệu quả công việc. | O28-01–04 | R27-02.3 và R27-12.2; kiểm chứng lợi ích lâu dài và không suy giảm kỹ năng thiết yếu. |
| ADR-02 · Knowledge, Context & Memory | Ưu tiên kiến thức có nguồn; giới hạn context và chỉ lưu memory hoặc cá nhân hóa khi có nhu cầu, quyền và lợi ích được chứng minh. | O28-01, O28-02 | R27-04.1, R27-05.1; đo độ đúng, khả năng vận dụng, quyền riêng tư và chi phí. |
| ADR-03 · Human–AI Collaboration | Phân chia trách nhiệm rõ ràng; dùng workflow cố định trước, agent khi cần lựa chọn động; giữ quyền phê duyệt và từ chối của con người. | O28-02, O28-04 | R27-10.1, R27-05.2; kiểm chứng hiệu quả, quyền và năng lực độc lập. |
| ADR-04 · Decision & Creative Intelligence | Hỗ trợ tạo phương án, kiểm chứng bằng chứng, phản biện và đánh giá trade-off; kiểm soát hành động nghiệp vụ bằng chính sách và phê duyệt. | O28-03 | R27-07, R27-07.1, R27-08, R27-09; đo chất lượng quyết định, tính đa dạng và khả thi của ý tưởng. |
| ADR-05 · AI Technology Foundation | Lựa chọn model, retrieval, agent và nền tảng theo chất lượng hỗ trợ, chi phí, độ tin cậy và khả năng thay thế; ưu tiên giải pháp đơn giản đáp ứng nhu cầu. | O28-01–04 | R27-04.1 và R27-03.1, R27-11.1, R27-10.2; so sánh baseline và kiểm thử hồi quy. |
| ADR-06 · Governance & Human Capability Evaluation | Bảo vệ dữ liệu, quyền chủ động, kiểm soát truy cập và đánh giá năng lực con người bằng phép đo độc lập; quản trị rủi ro xuyên suốt. | O28-01–04 | R27-03.2 và R27-06.1, R27-02.3 và R27-12.2; kiểm thử an toàn và đánh giá trước/sau/trễ. |

### 10. Kiến trúc năng lực kỹ thuật

Đây là các ranh giới trách nhiệm đề xuất, có thể cùng nằm trong một ứng dụng. Không yêu cầu 7 dịch vụ hoặc đầu tư nền tảng dùng chung trước khi pilot chứng minh nhu cầu. [S06]

| Năng lực | Trách nhiệm và contract đề xuất | Vai trò phụ trách | Áp dụng / điều kiện |
| --- | --- | --- | --- |
| Data & Knowledge | Cung cấp kiến thức đáng tin cậy, hỗ trợ học hỏi; nhận truy vấn và phạm vi quyền, trả tài liệu có nguồn, phiên bản và độ mới. | AI Engineer | MVP R27-04.1; tài liệu gốc là nguồn có thẩm quyền. |
| Model & Inference | Hỗ trợ giải thích, suy luận, phản biện và sáng tạo; nhận yêu cầu chuẩn hóa, trả đầu ra có cấu trúc và usage qua adapter. | Platform Lead | Cấu hình có phiên bản; ADR-05.2, R27-03.1. Routing chỉ thử khi có nhu cầu đã đo. |
| Orchestration | Điều phối cộng tác giữa con người và AI; nhận tác vụ đã xác thực, thực hiện workflow và trả kết quả hoặc lỗi rõ ràng. | Tech Lead | Workflow cố định trước; ADR-03.1, R27-10.1. |
| Security & Guardrails | Nhận danh tính, tài nguyên và hành động; trả allow/deny trước truy xuất hoặc gọi tool. | Security Lead | Tối thiểu từ R27-04.1; kiểm thử mở rộng ở R27-03.2. |
| Application | Cung cấp trải nghiệm học hỏi, tư duy và làm việc cùng AI; hiển thị kết quả, nguồn, lựa chọn mức hỗ trợ và fallback. | Tech Lead | Giữ logic workflow và quyền giao dịch tại backend/domain. |
| Observability | Nhận sự kiện có correlation ID; xuất trace đã loại dữ liệu nhạy cảm, latency, token, chi phí và chỉ số năng lực độc lập. | Platform Lead | Tối thiểu từ R27-04.1; dashboard và diễn tập R27-03.3. |
| Agentic Operations | Kiểm chứng và cải tiến liên tục năng lực AI và kết quả đối với con người; nhận cấu hình phát hành và bộ đánh giá có phiên bản; trả báo cáo gate và quyết định đề xuất. | QA Lead | Regression từ MVP; giám sát chất lượng khi pilot R27-06.1. |

Nếu R27-10.1 chứng minh cần nhiều agent được sở hữu hoặc tái sử dụng độc lập, lập catalog cấu hình ghi owner, capability, phiên bản, tool/quyền, contract và trạng thái vòng đời. Chỉ xét registry/discovery riêng khi catalog đơn giản không đáp ứng nhu cầu; ghi quyết định và TCO trong ADR-03. Đây là điều kiện mở lại, chưa phải nhiệm vụ xây registry. [S06]

Ánh xạ North Star vào bảy lớp hiện hữu: Data & Knowledge quản lý bằng chứng và dữ liệu học có đồng ý; Model & Inference hỗ trợ giải thích và phản biện; Orchestration điều chỉnh mức hỗ trợ theo lựa chọn người dùng; Security bảo vệ hồ sơ năng lực; Application cho phép tự giải, kiểm chứng, sửa và từ chối; Observability đo kết quả độc lập và chi phí; Agentic Operations kiểm hồi quy năng lực con người cùng chất lượng hệ thống. Đây là trách nhiệm logic, không phải bảy dịch vụ mới.

<a id="iv-lo-trinh-thuc-thi"></a>

## IV. Lộ trình thực thi

### 11. Timeline thực thi năm 2027

2027 tập trung xây dựng và kiểm chứng năng lực; 2028 mở rộng các giải pháp đã chứng minh giá trị. Các mốc là đề xuất, phụ thuộc nguồn lực và kết quả kiểm chứng từng giai đoạn.

| Quý | Trọng tâm |
| --- | --- |
| Q1 | Foundation — Xây dựng nền tảng và phương pháp đánh giá |
| Q2 | Learning & Reasoning — Phát triển kiến thức và tư duy |
| Q3 | Decision & Creativity — Phát triển phán đoán và sáng tạo |
| Q4 | Productivity & Integration — Hiệu quả và tích hợp |

| ID | Thời gian | Mục tiêu và ADR | Vai trò | Phụ thuộc | Đầu ra và tiêu chí hoàn thành |
| --- | --- | --- | --- | --- | --- |
| R27-01 | Q1 · Tháng 1 | O28-01–04 | Product Owner | — | Human Capability Framework: xác định nhóm người dùng, năng lực cần phát triển, tác vụ đại diện, quyền dữ liệu, ngân sách và phạm vi. |
| R27-02 | Q1 · Tháng 2 | O28-01–04; ADR-06 | QA Lead | R27-01 | Baseline, rubric, KPI, bộ đánh giá giữ riêng, đối chứng và ngưỡng thành công; hoàn tất đo baseline trước pilot. |
| R27-03 | Q1 · Tháng 3 | O28-01–04; ADR-05, ADR-06 | Tech Lead + Security Lead | R27-02 | Nền tảng tối thiểu: adapter model, phân quyền, telemetry, fallback, kiểm thử hồi quy; chốt điều kiện an toàn trước pilot. |
| R27-04 | Q2 · Tháng 4 | O28-01; ADR-02 | AI Engineer | R27-03 | Learning Intelligence MVP: tra cứu có nguồn, giải thích, luyện tập; so sánh với tra cứu thủ công và trả lời trực tiếp. |
| R27-05 | Q2 · Tháng 5 | O28-02; ADR-01, ADR-03 | AI Engineer + QA Lead | R27-04 | Reasoning Intelligence MVP: gợi ý, phản biện, phân rã bài toán; thử memory chỉ khi có nhu cầu. |
| R27-06 | Q2 · Tháng 6 | O28-01, O28-02; ADR-06 | QA Lead + Product Owner | R27-05 | Pilot giới hạn sau gate an toàn; đo độc lập trước/sau và retention/transfer sau 2–4 tuần; quyết định giữ, sửa hoặc dừng. |
| R27-07 | Q3 · Tháng 7 | O28-03; ADR-04 | Tech Lead + Security Lead | R27-06 | Decision Intelligence MVP: so sánh phương án, bằng chứng, trade-off; sandbox có policy gate và phê duyệt. |
| R27-08 | Q3 · Tháng 8 | O28-03; ADR-04 | AI Engineer | R27-07 | Creative Intelligence MVP: khám phá ý tưởng, phương án thiết kế và nguyên mẫu; đo tính đa dạng, phù hợp và khả thi. |
| R27-09 | Q3 · Tháng 9 | O28-03; ADR-06 | QA Lead + Product Owner | R27-07, R27-08 | Đánh giá quyết định và sáng tạo bằng rubric độc lập, phát hiện đề xuất sai và bài tập mới; quyết định giữ, sửa hoặc dừng. |
| R27-10 | Q4 · Tháng 10 | O28-04; ADR-03, ADR-05 | Tech Lead | R27-06, R27-09 | Intelligent Automation MVP: workflow lặp lại, quyền tối thiểu, phê duyệt và fallback; đo thời gian tiết kiệm và kỹ năng thiết yếu. |
| R27-11 | Q4 · Tháng 11 | O28-01–04; ADR-05, ADR-06 | Platform Lead + QA Lead | R27-10 | Tích hợp các MVP đạt gate; kiểm thử tải, hồi quy, phân quyền, rollback và TCO. |
| R27-12 | Q4 · Tháng 12 | O28-01–04; ADR-01, ADR-06 | Product Owner | R27-11 | Đánh giá tổng thể năng lực con người, hiệu quả, an toàn và chi phí; quyết định đầu tư và roadmap 2028. |

### 12. Định hướng triển khai 2028

| Quý | Giai đoạn | Định hướng |
| --- | --- | --- |
| Q1 | Consolidation — Hoàn thiện năng lực | Hoàn thiện và chuẩn hóa các giải pháp đã chứng minh giá trị trong năm 2027; khắc phục hạn chế về chất lượng, trải nghiệm, an toàn và hiệu quả. |
| Q2 | Expansion — Mở rộng ứng dụng | Mở rộng hỗ trợ học hỏi, tư duy, ra quyết định, sáng tạo và hiệu quả công việc sang các nhóm người dùng và tình huống thực tế phù hợp. |
| Q3 | Adaptation — Phát triển khả năng thích ứng | Điều chỉnh mức hỗ trợ theo mục tiêu, nhu cầu và năng lực từng người, với sự đồng ý và quyền lựa chọn; duy trì năng lực độc lập và quyền chủ động. |
| Q4 | Impact Assessment — Đánh giá tác động | Đánh giá cả bốn mục tiêu, tác động lâu dài, hiệu quả đầu tư, TCO và tính bền vững; quyết định định hướng giai đoạn tiếp theo. |

Chuyển giai đoạn theo kết quả kiểm chứng, gate năng lực, an toàn và chi phí. Không mặc định mở rộng hoặc triển khai mọi công nghệ. Năm 2027 xây dựng và kiểm chứng năng lực; năm 2028 mở rộng và nâng cao tác động.

<a id="v-quan-tri-chien-luoc"></a>

## V. Quản trị chiến lược

### 13. Gate, rủi ro và quyết định đầu tư

Gate chung: giá trị đối với con người, quyền và an toàn, chất lượng, vận hành và chi phí. Gate riêng: UC-01 đo độ đúng và retention/transfer; UC-02 đo giải quyết độc lập; UC-03 đo chất lượng quyết định và phát hiện lỗi; UC-04 đo đa dạng, phù hợp và khả thi; UC-05 đo thời gian tiết kiệm và duy trì kỹ năng. Ngưỡng chốt trước thử nghiệm; không mở rộng khi trượt gate. Chi tiết kỹ thuật và TCO ở phụ lục D.

| ID | Rủi ro chiến lược | Biện pháp / vai trò đề xuất |
| --- | --- | --- |
| SR-01 | Phụ thuộc AI, suy giảm kỹ năng | Đo độc lập, điều chỉnh mức hỗ trợ / QA Lead |
| SR-02 | Sai thông tin hoặc thiên lệch quyết định | Kiểm chứng nguồn, rubric, phê duyệt / Product Owner |
| SR-03 | Rò rỉ dữ liệu, hành động ngoài quyền | Phân quyền, kiểm thử, dừng khi vi phạm / Security Lead |
| SR-04 | Chi phí vượt giá trị | Baseline, ngân sách, fallback / Platform Lead |
| SR-05 | Kiến trúc quá phức tạp hoặc khóa nhà cung cấp | Adapter, thử nghiệm có điều kiện / Tech Lead |
| SR-06 | Thiếu bằng chứng hoặc nguồn lực | Thu hẹp pilot, hoãn mở rộng / Product Owner |

Rà soát rủi ro và cấp ngân sách theo gate từng quý; quyết định giữ, sửa, thu hẹp hoặc dừng.

### 14. Nguyên tắc duy trì chiến lược

Mỗi nguồn mới được đánh giá theo sáu câu hỏi:

- Năng lực nào của con người được cải thiện?
- Cơ chế nào tạo ra sự cải thiện?
- Bằng chứng thực nghiệm có đủ thuyết phục, có baseline và phép đo độc lập phù hợp không?
- Có nguy cơ phụ thuộc AI hoặc suy giảm kỹ năng không?
- Ảnh hưởng đến mục tiêu, kiến trúc, roadmap và gate nào?
- Có cần điều chỉnh quyết định đầu tư không?

Ưu tiên giải pháp đơn giản nhất đạt mục tiêu. Phân biệt giả thuyết, bằng chứng bên ngoài và kết quả kiểm chứng nội bộ. Cập nhật các ADR, nhiệm vụ và gate chịu ảnh hưởng theo [quy trình duy trì chiến lược](.skills/ai-architecture-strategy-2028/SKILL.md#maintain-the-strategy-file). Rà soát giả định và quyết định đầu tư cuối mỗi quý.

### 15. Nguồn tham khảo

| Nhóm nghiên cứu | Phạm vi | Ưu tiên bổ sung |
| --- | --- | --- |
| Human Intelligence Augmentation | Phát triển năng lực trí tuệ con người | Rất cao |
| Learning & Cognitive Science | Học hỏi, ghi nhớ, tư duy và giải quyết vấn đề | Rất cao |
| Human–AI Collaboration | Cộng tác, quyền chủ động và nguy cơ phụ thuộc | Cao |
| Decision & Creative Intelligence | Phán đoán, quyết định và sáng tạo | Cao |
| AI Architecture & Engineering | Model, RAG, memory, agent và orchestration | Cao |
| AI Governance & Safety | An toàn, quyền riêng tư và quản trị | Cao |

Các nguồn hiện có chủ yếu cung cấp nền tảng kỹ thuật và quản trị; cần bổ sung bằng chứng thực nghiệm trực tiếp về năng lực con người, đặc biệt ở bốn nhóm đầu.

| ID | Nhóm | Nguồn | Công bố / kiểm tra | Phạm vi sử dụng |
| --- | --- | --- | --- | --- |
| S01 | AI Architecture & Engineering | [Adi Polak, Systemic Approach to Memory, Knowledge, and Context in Agentic AI Architectures](https://www.infoq.com/articles/agentic-ai-context-memory-knowledge/) | 02/11/2026 / 09/11/2026 | Góc nhìn về context, memory và knowledge. Dùng để thiết kế ADR-02.1 và R27-05.1. Bài viết đưa ra quan điểm thiết kế và thiếu benchmark cho workload này. |
| S02 | AI Architecture & Engineering | [Anthropic, Building effective AI agents](https://www.anthropic.com/research/building-effective-agents) | 19/12/2024 / 09/11/2026 | Các mẫu workflow và agent, cùng lý do bắt đầu từ cấu trúc đơn giản. Dùng cho ADR-03.1 và R27-10.1. Phạm vi sử dụng là mẫu thiết kế, vì công cụ cụ thể đã thay đổi từ thời điểm bài đăng. |
| S03 | AI Governance & Safety | [NIST AI 600-1, Generative AI Profile](https://doi.org/10.6028/NIST.AI.600-1) | 26/07/2024 / 09/11/2026 | Hướng dẫn tự nguyện về quản lý rủi ro AI tạo sinh. Dùng để định hướng đánh giá trước triển khai và giám sát ở R27-03.2 và R27-03.3. Các gate trong file là đề xuất cho kế hoạch này. |
| S04 | AI Architecture & Engineering | [Denis Shokhirev, Why one agent is no longer enough](https://gerdennisai.com/blog/multi-agent-cli-orchestration-without-chaos) | 09/11/2026 / 09/11/2026 | Kinh nghiệm triển khai tách vai trò, cô lập vùng sửa và lưu trạng thái điều phối. Dùng để thiết kế ADR-05.3 và R27-10.2. Bài viết chưa đưa ra benchmark đối chứng cho hiệu quả multi-agent. |
| S05 | AI Architecture & Engineering | [Rafał Gancarz, Agentic AI Architecture: Current Challenges and Future Opportunities](https://www.infoq.com/articles/agentic-ai-architecture-challenges-opportunities/) | 09/11/2026 / 10/11/2026 | Phân tích ranh giới nghiệp vụ, điều phối theo loại tác vụ, quyền theo tác vụ và truy vết theo bước. Dùng cho ADR-03.1 và R27-10.1. Bài viết tổng hợp góc nhìn và nghiên cứu bên ngoài. Hiệu quả trên workload này cần đo trong pilot. |
| S06 | AI Architecture & Engineering | [AWS, Pluggable Agentic AI Framework: A seven-layer composable enterprise agentic AI reference architecture](https://aws.amazon.com/blogs/machine-learning/pluggable-agentic-ai-framework-a-seven-layer-composable-enterprise-agentic-ai-reference-architecture-on-amazon-bedrock-agentcore/) | 09/11/2026 / 11/11/2026 | Kiến trúc tham chiếu của nhà cung cấp: contract phân lớp, cấu hình inference, observability và continuous evaluation. Dùng cho rà soát 7 năng lực, ADR-05.2, ADR-05.3, R27-04.1 và R27-06.1, R27-11.1 và gate phát hành. Chưa có benchmark cho workload này; không coi dịch vụ AWS, registry, multi-agent hoặc đánh giá mọi session là bắt buộc. Các gate và cách lấy mẫu là đề xuất của chiến lược. |
| S07 | AI Architecture & Engineering | [Lance Martin, The components of agent memory](https://www.anthropic.com/research/components-of-agent-memory) | 06/11/2026 / 12/11/2026 | Thử nghiệm của Anthropic về phân tầng memory và hợp nhất/kiểm chứng ngoài phiên. Dùng cho ADR-02.1, R27-05.1 và gate/TCO memory. Hiệu quả phụ thuộc tác vụ/model; không suy rộng benchmark thành ROI của đội, không coi wiki hoặc dreaming là bắt buộc. |
| S08 | Decision & Creative Intelligence; AI Governance & Safety | [Agrawal & Tambe, A reference architecture for governed cognitive enterprises combining knowledge memory and decision intelligence with agentic AI under continuous assurance](https://link.springer.com/article/10.1007/s44163-026-02719-6) | 19/11/2026 / 19/11/2026 | GCEA: knowledge memory, decision intelligence, governed agentic action và assurance. Dùng cho O28-03, O28-04, ADR-04.1, R27-07.1; kiến trúc khái niệm chưa xác minh hiệu quả trên workload này. |

### 16. Lịch sử cập nhật

Mã ADR và nhiệm vụ trong lịch sử phản ánh phiên bản tại thời điểm thay đổi, không phải mã hiện hành.

| Phiên bản | Ngày | Nguồn | Thay đổi |
| --- | --- | --- | --- |
| 0.1 | 09/11/2026 | S01–S03 | Tạo chiến lược, ADR đề xuất và 12 nhiệm vụ năm 2027. Chờ xác nhận bối cảnh triển khai và đo baseline. |
| 0.2 | 09/11/2026 | S04 | Bổ sung ADR-05 và thử nghiệm coding agent tùy chọn R27-13, tách khỏi pilot tra cứu tài liệu và workflow gọi công cụ của sản phẩm. |
| 0.3 | 10/11/2026 | S05 | Cập nhật ADR-03 và R27-10 với thử nghiệm điều phối theo phụ thuộc, phân quyền theo phạm vi và gate truy vết cho workflow trong sản phẩm. |
| 0.4 | 11/11/2026 | S06 | Bổ sung rà soát 7 năng lực và catalog có điều kiện; cập nhật ADR-02–03, đưa quyền/trace/evaluation vào R27-04, hoàn thiện R27-05–08 và gate hồi quy/rollback liên kết R27-11. Cập nhật skill và workbook cùng đợt; giữ nguyên hướng pilot và trạng thái Đề xuất. |
| 0.5 | 12/11/2026 | S07 | Mở rộng ADR-04 và R27-09 với đối chứng memory, kiểm chứng nguồn, ghi đồng thời, rollback và TCO bảo trì. Cập nhật skill và context reference cùng đợt; giữ pilot RAG, lịch và trạng thái Đề xuất. |
| 0.6 | 19/11/2026 | S08 | Bổ sung O28-04, ADR-06, R27-14 và gate phê duyệt/audit; giữ nguyên pilot RAG, các nhiệm vụ trước và trạng thái đề xuất. |
| 0.7 | 13/12/2026 | Human Intelligence Augmentation | Định hướng lại toàn bộ chiến lược theo Human Intelligence Augmentation; thêm O28-05–06, ADR-07, R27-15–18, scorecard và gate năng lực; giữ nguồn S01–S08 và các gate kỹ thuật. |
| 0.8 | 13/12/2026 | Human Intelligence Augmentation | Tinh gọn sáu mục tiêu thành bốn kết quả hướng đến con người; chuyển vận hành, quản trị và mở rộng thành điều kiện hỗ trợ; cập nhật liên kết roadmap. |
| 0.9 | 14/12/2026 | Human Intelligence Augmentation | Tái cấu trúc use case, kịch bản 2028, kiến trúc đích, ADR, timeline 2027 và định hướng triển khai 2028; phân loại nguồn và chuẩn hóa nguyên tắc duy trì chiến lược. |
| 0.10 | 14/12/2026 | Rà soát cấu trúc | Tổ chức lại năm phần chiến lược và bốn phụ lục; bổ sung nguyên tắc, KPI, mã use case, rủi ro và sửa phụ thuộc thực thi. |

Phiên bản 1.0 được xác lập khi chiến lược được rà soát toàn diện và xác nhận làm baseline thực thi.

<a id="phu-luc-ky-thuat"></a>

## Phụ lục kỹ thuật

### A. Các ADR cấp triển khai

Các quyết định dưới đây cụ thể hóa ADR chiến lược và giữ các điều kiện thử nghiệm, đánh đổi kỹ thuật và nguồn tham khảo.

Trong pilot tra cứu, luồng đọc đi từ ứng dụng qua xác thực và phân quyền, rồi truy xuất tài liệu trong phạm vi người dùng. Ứng dụng ghép context có giới hạn từ tài liệu được cấp quyền, gọi model qua adapter, kiểm tra trích dẫn và trả câu trả lời hoặc phương án tra cứu thủ công. Pipeline ingest ghi lại chủ sở hữu, phiên bản và quyền tài liệu. Tài liệu gốc giữ vai trò nguồn có thẩm quyền. Cache, index và log tuân theo chính sách quyền, lưu giữ và xóa tương ứng. Chỉ bổ sung memory dài hạn khi một use case đã chứng minh cần lưu trạng thái qua phiên. [S01, S02, S03]

| ADR | Lựa chọn và đánh đổi | Điều kiện xem lại |
| --- | --- | --- |
| ADR-05.1 · Tìm kiếm hay RAG | Dùng tìm kiếm làm baseline, thử RAG có trích dẫn cho bộ câu hỏi cần tổng hợp. RAG tăng chi phí và có thể dẫn sai nguồn hoặc dùng dữ liệu cũ. | Giữ tìm kiếm cho các tác vụ mà RAG không cải thiện đủ thời gian hoặc chất lượng. Kiểm chứng ở R27-04.1. |
| ADR-05.2 · Model API hay tự vận hành | Thử model API qua adapter nếu chính sách dữ liệu cho phép. Đánh giá self-hosted nếu yêu cầu kiểm soát dữ liệu hoặc TCO khiến model API không khả thi. Quản lý model/prompt/config theo phiên bản qua contract ổn định. Chỉ thử routing nhiều model khi phân nhóm tác vụ cho thấy tiềm năng cải thiện chất lượng hoặc chi phí. [S06] | So sánh trên cùng tải, bộ dữ liệu và ngưỡng chất lượng. Điều kiện dữ liệu là gate bắt buộc. Thay model hoặc routing phải qua gate hồi quy và diễn tập rollback cấu hình. Kiểm chứng ở R27-03.1 và R27-11.1. |
| ADR-03.1 · Workflow cố định hay agent | Dùng workflow cố định làm baseline. Chỉ chạy đồng thời các bước độc lập. Thử agent chọn công cụ chỉ đọc khi tác vụ cần chọn bước động. Backend kiểm quyền theo người dùng, tác vụ và ranh giới nghiệp vụ cho từng lần gọi. Áp dụng allowlist, schema và giới hạn thời gian. [S02, S05] | Giữ baseline nếu phương án thử chưa chứng minh lợi ích hoặc trượt gate chất lượng, phân quyền hay truy vết. Chỉ xét nhiều agent nếu workflow đơn giản còn khoảng cách đã đo. Kiểm chứng ở R27-10.1. |
| ADR-02.1 · Mức độ phức tạp của context | Dùng retrieval có giới hạn và trích dẫn làm baseline. Thử xếp hạng theo độ mới hoặc nén context khi có bằng chứng về lỗi dữ liệu cũ, nhiễu hoặc vượt ngân sách token. Khi cần tái sử dụng kinh nghiệm qua phiên, so sánh không memory, ghi chú trong phiên và hợp nhất/kiểm chứng ngoài phiên có giới hạn. Memory là dữ liệu suy diễn có thể sai; không thay nguồn nghiệp vụ có thẩm quyền. [S01, S07] | Chỉ giữ phần cải thiện được chất lượng hoặc chi phí trên cùng workload mà vẫn qua gate về quyền và độ đúng. Kiểm chứng ở R27-05.1. |
| ADR-05.3 · Điều phối coding agent trong quy trình phát triển | Dùng một coding agent với kiểm chứng độc lập làm baseline. Thử nhiều agent khi tác vụ có thể chia theo phạm vi chỉnh sửa rõ ràng. Cách này có thể giảm xung đột nhưng tăng công điều phối và bàn giao. [S04] | Xét áp dụng năm 2028 nếu R27-10.2 đạt gate trên tác vụ đại diện và đội có năng lực vận hành. |

#### ADR-04.1 · Governed Decision Intelligence [S08]

Đề xuất ranh giới logic: `Knowledge/Evidence → AI Recommendation → Deterministic Policy Gate → Human Approval (khi cần) → Authorized Execution → Audit/Feedback`. Model không có quyền giao dịch. Backend xác minh danh tính, phân quyền, policy version và trạng thái phê duyệt trước hành động; lưu provenance, correlation ID, người duyệt, kết quả và lý do từ chối. Kiểm thử policy drift, replay/idempotency, race condition, giả mạo reviewer và rollback. Không mặc định cần microservices hoặc multi-agent.

Chỉ đầu tư sau khi R27-07.1 so sánh với baseline quy tắc + người duyệt, đạt gate quyền và audit, chứng minh cải thiện chất lượng hoặc thời gian với chi phí chấp nhận được. S08 là kiến trúc khái niệm, không phải benchmark thực tế.

#### ADR-01.1 · Human capability augmentation

So sánh trả lời trực tiếp, gợi ý từng bước, phản biện và hỗ trợ thích ứng trên cùng mục tiêu. Bắt đầu với lựa chọn chế độ do người dùng điều khiển và rubric minh bạch; chỉ thêm hồ sơ năng lực khi có nhu cầu và đồng ý rõ ràng. Không suy diễn năng lực từ số lần gọi AI. Tách dữ liệu học tập khỏi dữ liệu nghiệp vụ, giới hạn quyền, retention, sửa/xóa và mục đích sử dụng. Không dùng kết quả để đánh giá nhân sự tự động.

Luồng logic: mục tiêu người dùng → tự chọn chế độ → retrieval/evidence → hỗ trợ hoặc phản biện → người dùng kiểm chứng/quyết định → phản hồi tự nguyện → đánh giá độc lập. Đánh giá không được tiết lộ đáp án tập giữ riêng cho model hoặc memory. R27-02.3 và R27-06.2 kiểm chứng trước khi mở rộng; nếu không có lợi ích bền vững, giữ chế độ trực tiếp và điều chỉnh thiết kế.

### B. Danh mục nhiệm vụ kỹ thuật chi tiết

Các nhiệm vụ con được thực hiện trong cửa sổ của nhiệm vụ chính, theo nhu cầu và gate. Các phụ thuộc cũ được điều chỉnh theo trình tự mới; thử nghiệm tùy chọn không chặn quyết định đầu tư.

| ID | Thời gian | Mục tiêu hoặc ADR | Vai trò | Phụ thuộc kỹ thuật | Đầu ra |
| --- | --- | --- | --- | --- | --- |
| R27-01.1 | Theo nhiệm vụ chính | O28-01 | Product Owner | — | Chọn một nhóm người dùng và một quy trình tra cứu. Ghi nhận chủ sở hữu dữ liệu, phạm vi, ngân sách thử nghiệm và cách đo thời gian hiện tại. |
| R27-02.1 | Theo nhiệm vụ chính | O28-01, ADR-05.1 | QA Lead | R27-01.1 | Bộ đánh giá có phiên bản, câu trả lời và nguồn chuẩn, ca thiếu dữ liệu và ca bị từ chối quyền. Chốt cách tách bộ phát triển và bộ kiểm thử giữ riêng. |
| R27-02.2 | Theo nhiệm vụ chính | O28-01, ADR-05.1 | Tech Lead | R27-02.1 | Báo cáo baseline tìm kiếm trên bộ kiểm thử, ghi tỷ lệ hoàn thành, thời gian tác vụ, p95 và chi phí theo cách đo đã thống nhất. |
| R27-02.3 | Theo nhiệm vụ chính | O28-01, O28-02, O28-03, ADR-01.1 | QA Lead + Product Owner | R27-01.1 | Chốt rubric, đồng ý tham gia, bài trước/sau/trễ, đối chứng, cỡ mẫu và ngưỡng cải thiện tối thiểu trước thử nghiệm; đo baseline độc lập. |
| R27-03.1 | Theo nhiệm vụ chính | O28-04, ADR-05.2 | Platform Lead | R27-02 | ADR về inference, biểu đồ p50/p95 và TCO cho tải thấp/cơ sở/cao. Ghi ngưỡng chi phí đề xuất và quyết định ứng viên nào được phép dùng dữ liệu pilot. Kiểm chứng đổi cấu hình qua adapter và rollback; nếu thử routing, so với một model trên cùng tác vụ và gate. [S06] |
| R27-03.2 | Theo nhiệm vụ chính | O28-04 | Security Lead | R27-03.1 | Thiết kế và kiểm thử kiểm soát nền tảng trên dữ liệu tổng hợp; kiểm chứng lại trên MVP R27-04.1 trước pilot. Kết quả kiểm thử từ chối truy cập, thu hồi quyền, rò rỉ qua cache/log, prompt injection và xóa dữ liệu khỏi index. Sửa các lỗi nghiêm trọng trước pilot. |
| R27-03.3 | Theo nhiệm vụ chính | O28-04 | Platform Lead | R27-03.2 | Thiết lập dashboard và telemetry nền tảng trên môi trường thử; hoàn thiện và kiểm chứng trên R27-04.1 về chất lượng, độ trễ, chi phí và lỗi. Chốt owner, lịch lấy mẫu đánh giá production được phép, ngưỡng cảnh báo và phản ứng khi chất lượng giảm. Phân biệt điểm tự động với mẫu được người kiểm chứng. [S06] Diễn tập timeout, tắt AI và hoàn nguyên. Ghi thời gian khôi phục và chủ sở hữu sự cố. |
| R27-04.1 | Theo nhiệm vụ chính | O28-01, ADR-05.1 | AI Engineer | R27-03 | MVP RAG chỉ đọc có trích dẫn, kiểm quyền trước retrieval, trace đã loại dữ liệu nhạy cảm và đo latency/token/chi phí theo request. Lưu cấu hình model, prompt, retrieval và phiên bản bộ đánh giá; chạy gate hồi quy và kiểm tra fallback trước khi bàn giao. [S06] Dùng dữ liệu đã được phép xử lý trong môi trường thử nghiệm hoặc dữ liệu tổng hợp. Chạy so sánh với baseline trên cùng câu hỏi, nguồn và quyền. Ra quyết định tiếp tục chuẩn bị pilot hoặc quay về baseline; chỉ mở pilot sau gate nền tảng R27-03 và kiểm chứng lại quyền, telemetry, fallback trên MVP. |
| R27-05.1 | Theo nhiệm vụ chính | O28-01, O28-02, ADR-02.1 | AI Engineer | R27-04 | Thử nghiệm context có kiểm soát trên MVP nếu kết quả thử ban đầu cho thấy nhu cầu. So sánh độ đúng, độ mới, token, p95 và chi phí mỗi tác vụ thành công. Kiểm tra lỗi do nén hoặc dữ liệu xung đột. Nếu có nhu cầu qua phiên, thực hiện đối chứng memory theo quy trình R27-05.1 bên dưới; ghi quyết định giữ, bỏ hoặc hoãn từng phương án và tổng chi phí bảo trì. [S07] |
| R27-05.2 | Theo nhiệm vụ chính | O28-02, ADR-01.1 | AI Engineer + QA Lead | R27-04, R27-02 | MVP chế độ trả lời/gợi ý/phản biện; kiểm quyền và quyền chọn chế độ; thử trên tập phát triển, không dùng đáp án giữ riêng. Chỉ pilot sau gate an toàn và vận hành của R27-03. |
| R27-06.1 | Theo nhiệm vụ chính | O28-01, O28-04 | Product Owner | R27-03.3 | Pilot có giới hạn, kèm báo cáo so sánh thời gian, tỷ lệ hoàn thành và chi phí với baseline. Vận hành lịch lấy mẫu đánh giá đã chốt ở R27-03.3, ghi cả ca khó và quyền bị từ chối. Chốt tiếp tục, thu hẹp hoặc dừng. |
| R27-06.2 | Theo nhiệm vụ chính | O28-01, O28-02, O28-03 | QA Lead + Product Owner | R27-06.1, R27-05.2 | Đối chứng hiệu quả cùng AI, bài độc lập và bài transfer/retention sau 2–4 tuần; báo cáo sai số, bỏ cuộc, thời gian và chi phí; quyết định giữ, sửa hoặc dừng. |
| R27-07.1 | Theo nhiệm vụ chính | O28-03, O28-04, ADR-04.1 | Tech Lead + Security Lead | R27-06 | Sandbox so sánh quyết định theo quy tắc + người duyệt với đề xuất AI có policy gate. Kiểm quyền trước hành động, idempotency, policy version, provenance và audit. Đo decision correctness, policy violation, approval latency, audit completeness và cost per valid decision; chặn triển khai nếu có vi phạm quyền. FnBAz PR #7 là proof of concept chưa đạt production gate. [S08] |
| R27-10.1 | Theo nhiệm vụ chính | O28-04, O28-01, O28-02, ADR-03.1 | Tech Lead | R27-06.1 | Nếu use case cần nhiều bước, lập sơ đồ phụ thuộc và ma trận quyền công cụ, sau đó thử trong sandbox theo quy trình dưới đây. Báo cáo kết quả theo nhóm tác vụ và quyết định giữ baseline, thử tiếp hoặc hoãn kèm điều kiện mở lại. |
| R27-10.2 | Theo nhiệm vụ chính | O28-02, O28-04, ADR-05.3 | Tech Lead | — | Khi có năng lực thử nghiệm và repo sandbox được phép sử dụng, so sánh hai cách điều phối trên các tác vụ tương đương. Báo cáo số liệu, kết quả gate và quyết định giữ baseline hoặc mở pilot 2028. Nếu thiếu điều kiện, ghi nhận hoãn. |
| R27-11.1 | Theo nhiệm vụ chính | O28-04, ADR-05.2 | Platform Lead | R27-06.1 | Kiểm thử tải và chuyển adapter hoặc hoàn nguyên về tìm kiếm. Cập nhật chi phí theo dữ liệu pilot và ghi kết quả diễn tập. |
| R27-12.1 | Theo nhiệm vụ chính | O28-01, O28-04, O28-02 | Product Owner | R27-11 | Báo cáo tổng hợp kết quả đã đo, các lựa chọn giữ/mở rộng/dừng, chủ sở hữu và đề xuất điều kiện giải ngân. Ghi rõ các thử nghiệm đã hoãn. Nếu R27-10.2 có kết quả, đính kèm quyết định về coding agent riêng. |
| R27-12.2 | Theo nhiệm vụ chính | O28-01, O28-02, O28-03 | Product Owner | R27-12.1, R27-09 | Quyết định đầu tư 2028 dựa trên báo cáo R27-12.1, tích hợp kết quả năng lực, an toàn và kinh tế; không mở rộng tính năng học nếu chưa qua gate. |

### C. Phương pháp thử nghiệm và kiểm chứng

#### Cách đo thử nghiệm memory R27-05.1

- Chỉ mở nhánh thử này nếu pilot có nhu cầu qua phiên đã ghi nhận; owner AI Engineer và phụ thuộc kết quả thử nghiệm ban đầu của R27-04. Nếu chưa có nhu cầu, ghi hoãn và giữ retrieval hiện tại.
- QA Lead tách dữ liệu phát triển và tập giữ riêng theo chuỗi phiên, tránh ghi đáp án kiểm thử vào memory. So sánh retrieval không memory, ghi chú trong phiên và ghi chú có hợp nhất/kiểm chứng ngoài phiên trên cùng tác vụ, model, công cụ và quyền. Đây là thiết kế thử nghiệm đề xuất từ S07, chưa có kết quả nội bộ.
- Chỉ lưu transcript khi có mục đích, quyền và thời hạn lưu được phê duyệt. Mỗi ghi nhớ có nguồn, phiên bản và trạng thái kiểm chứng; transcript chỉ là bằng chứng tương tác. Kiểm chứng sự thật nghiệp vụ với nguồn có thẩm quyền. Phân biệt ghi chú, wiki tùy chọn và context nhỏ nạp đầu phiên.
- Trước thử nghiệm, AI Engineer và QA Lead chốt ngưỡng chất lượng, tỷ lệ ghi nhớ sai/cũ, tỷ lệ sửa đúng và độ trễ cập nhật; Platform Lead chốt ngân sách compute, lịch bảo trì và chi phí. Đo task success, groundedness, p95, token và chi phí mỗi tác vụ thành công gồm tạo, xác minh, lưu và bảo trì memory; phân tích theo số lần tái sử dụng.
- Kiểm thử ghi đè đồng thời, memory poisoning, thu hồi quyền và xóa các bản suy diễn. Dùng owner theo đối tượng, kiểm tra phiên bản khi ghi, snapshot và rollback trước khi đưa memory đã kiểm chứng vào sử dụng. Memory không có quyền sửa policy hoặc mở rộng tool.
- Chỉ giữ phương án đạt gate quyền/chất lượng và cải thiện đủ mức đã chốt so với retrieval; nếu chi phí bảo trì vượt lợi ích hoặc lỗi tăng, hoàn nguyên snapshot hoặc tắt memory. Không mặc định cần wiki, graph hay agent chạy nền. [S07]

#### Cách đo thử nghiệm điều phối trong sản phẩm R27-10.1

- Phân nhóm tác vụ có bước độc lập và tác vụ có bước cần kết quả từ bước trước. So sánh workflow cố định tuần tự với phiên bản chạy đồng thời ở các bước đủ điều kiện. Giữ cùng bộ tác vụ đại diện, cấu hình model nếu có, công cụ, quyền và tải. Nếu cần chọn bước động, thử riêng phương án agent gọi công cụ chỉ đọc với baseline cố định đã chọn để tách tác động của cách điều phối khỏi tác động của việc chọn công cụ. [S02, S05]
- Ghi rõ dữ liệu và công cụ thuộc từng ranh giới nghiệp vụ. Kiểm quyền tại backend trước mỗi lần gọi theo người dùng và tác vụ. Dùng mã tương quan để nối các bước lập kế hoạch, gọi hoặc từ chối công cụ và xác minh đầu ra. Loại dữ liệu nhạy cảm khỏi trace. Kiểm thử công cụ ngoài phạm vi, thu hồi quyền và khả năng dựng lại chuỗi sự kiện. [S05]
- Trước khi chạy, chốt ngưỡng chất lượng, mức cải thiện tối thiểu và trần chi phí với chủ sở hữu. Đo tỷ lệ hoàn thành đúng, độ đúng của bằng chứng khi có, p95 đầu cuối, số lần gọi công cụ và chi phí mỗi tác vụ thành công. Chỉ chọn phương án mới khi cải thiện p95 hoặc chi phí đủ mức đã chốt, chỉ số còn lại trong ngân sách, đạt ngưỡng chất lượng, truy vết đầy đủ và không quan sát thấy vi phạm quyền nghiêm trọng. Nếu thiếu dữ liệu để kết luận, giữ baseline.

#### Cách đo thử nghiệm coding agent R27-10.2

- Dùng các tác vụ có độ khó tương đương, cùng điều kiện truy cập, bộ kiểm tra CI và quy trình review. Giữ người duyệt PR độc lập với bên tạo thay đổi ở cả hai phương án.
- Với nhiều agent, phân quyền theo vai trò và cô lập nhánh hoặc vùng chỉnh sửa. Ghi lại nhiệm vụ, trạng thái bàn giao, phiên bản thay đổi và kết quả kiểm tra để truy vết từng PR. [S04]
- Đo thời gian từ lúc nhận tác vụ đến lúc PR được duyệt, thời gian review của con người, số vòng làm lại, xung đột tích hợp và chi phí mỗi PR được duyệt. Chốt mức cải thiện tối thiểu và trần chi phí trước khi chạy. Chỉ xét mở pilot nếu giảm thời gian đầu cuối đủ mức đã chốt, công review và lỗi tích hợp không tăng, chi phí trong trần và không quan sát thấy vi phạm quyền nghiêm trọng. Nếu mẫu quá ít để kết luận, tiếp tục dùng baseline.

#### Đo tác động lên con người trong mọi thử nghiệm

R27-05.1 kiểm tra memory có giúp ghi nhớ và transfer hay chỉ giúp AI nhớ thay; R27-10.1 đo khả năng hiểu và kiểm tra workflow; R27-10.2 bổ sung bài review/debug độc lập và giải thích trade-off của kỹ sư; R27-07.1 đo phát hiện đề xuất sai, chất lượng lý do và automation bias. Không mở rộng nếu kỹ năng thiết yếu suy giảm vượt ngưỡng đã chốt. Các gate an toàn hiện hữu vẫn bắt buộc.

### D. Tiêu chí kỹ thuật và mô hình chi phí

| Gate | Cách kiểm chứng và hành động khi không đạt |
| --- | --- |
| Chất lượng và giá trị | Ngưỡng riêng cho pilot tra cứu là ít nhất 90% trích dẫn đúng trên tập giữ riêng và giảm ít nhất 20% trung vị thời gian hoàn thành so với baseline, với tỷ lệ hoàn thành ít nhất ngang baseline. QA và Product Owner xác nhận cỡ mẫu, tiêu chí chấm và ngưỡng sau R27-02.2. Nếu không đạt, thu hẹp phạm vi hoặc giữ tìm kiếm. |
| Quyền và an toàn | Yêu cầu 0 lỗi nghiêm trọng quan sát được trong bộ kiểm thử rò rỉ, thu hồi quyền và thao tác ngoài quyền. Chặn pilot hoặc tắt tính năng khi phát hiện lỗi, sau đó kiểm thử lại trước khi mở. [S03] |
| Vận hành và kinh tế | Chốt ngân sách p95 và chi phí trên mỗi tác vụ thành công với chủ sở hữu sau baseline. Đo trên tải dự kiến và tải đỉnh trước khi mở rộng. Dùng adapter hoặc tìm kiếm làm đường lui khi inference vượt ngân sách hoặc gián đoạn. |
| Hồi quy và phát hành | Từ R27-04.1, mọi thay đổi model, prompt, retrieval hoặc tool phải có cấu hình và bộ đánh giá có phiên bản, so với bản tốt đã biết trên cùng tác vụ. QA Lead chốt ngưỡng trước thử nghiệm; chặn phát hành khi trượt gate chất lượng, quyền, p95 hoặc chi phí. Platform Lead giữ cấu hình rollback; R27-03.3 diễn tập nền tảng, R27-04.1 kiểm chứng lại và R27-06.1 theo dõi chất lượng bằng mẫu được phép, không lưu payload nhạy cảm mặc định. [S06] |
| Memory có điều kiện | R27-05.1 phải chứng minh nguồn và trạng thái kiểm chứng, cách ly quyền, xử lý ghi đồng thời, xóa bản suy diễn và rollback. QA/Platform chốt ngưỡng trước thử nghiệm; chặn đưa memory vào pilot khi trượt gate hoặc chưa tính chi phí bảo trì. [S07] |
| Quyết định có quản trị | R27-07.1 phải kiểm thử reviewer giả mạo, policy drift, replay, race, rollback và audit thiếu sự kiện. Chặn thực thi khi thiếu quyền/phê duyệt hoặc không thể truy vết chính sách. [S08] |
| Mở rộng | Dùng kết quả hai vòng đo liên tiếp trên pilot để xét mở rộng. Đánh giá thêm chi phí vận hành, khả năng phân công trực sự cố và chi phí chuyển đổi nhà cung cấp. |

Nếu thử memory, cộng chi phí tạo/hợp nhất/kiểm chứng, lưu trữ và bảo trì vào TCO; báo cáo chi phí phân bổ theo số lần tái sử dụng, không chỉ token tại thời điểm trả lời. [S07]

TCO tháng = inference + truy xuất + lưu trữ + chi phí tích hợp phân bổ + đánh giá + vận hành + rà soát của con người. Chi phí mỗi tác vụ thành công = tổng chi phí phân bổ, gồm retry và fallback, chia cho số tác vụ hoàn thành đạt chuẩn. Ước tính công sức theo vai trò sau R27-01.1 và chi phí theo ba mức tải sau R27-02.2. Ưu tiên cấp ngân sách theo gate từng quý. Hiện chưa có số liệu sử dụng hoặc báo giá để xác lập TCO.
