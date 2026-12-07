# Awesome Voice Agents [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

[English](README.md) · **Tiếng Việt**

> Framework, model, công cụ và tài liệu mã nguồn mở để xây AI agent nói chuyện được bằng giọng nói, từ bot gọi điện thoại đến đồ chơi AI, robot và thiết bị nhà thông minh.

Bản tiếng Việt này là **phần hướng dẫn**: giải thích cách một voice agent hoạt động, gợi ý nên bắt đầu từ đâu, và liệt kê đầy đủ tài nguyên cho tiếng Việt. Danh sách đầy đủ gần 300 project nằm ở [bản tiếng Anh](README.md); mỗi nhóm bên dưới có link thẳng tới bảng tương ứng.

Mọi mục đều được kiểm tra trước khi đưa vào: repo GitHub còn tồn tại đúng tên và không bị archive, model và dataset trên Hugging Face còn truy cập được. Danh sách do [Assistant Core](https://github.com/assistant-core) duy trì.

## Mục lục

- [Voice agent hoạt động thế nào](#voice-agent-hoạt-động-thế-nào)
- [Bắt đầu từ đâu](#bắt-đầu-từ-đâu)
- [Các nhóm trong danh sách](#các-nhóm-trong-danh-sách)
- [Giọng nói tiếng Việt](#giọng-nói-tiếng-việt)
  - [Nhận dạng giọng nói tiếng Việt](#nhận-dạng-giọng-nói-tiếng-việt)
  - [Tổng hợp giọng nói tiếng Việt](#tổng-hợp-giọng-nói-tiếng-việt)
  - [Dữ liệu và benchmark tiếng Việt](#dữ-liệu-và-benchmark-tiếng-việt)
  - [Công cụ tiếng Việt](#công-cụ-tiếng-việt)
  - [Dịch vụ thương mại trong nước](#dịch-vụ-thương-mại-trong-nước)
- [Đóng góp](#đóng-góp)

## Voice agent hoạt động thế nào

Phần lớn voice agent chạy thực tế là một **chuỗi nối tiếp (cascade)**: mỗi khâu nghe, nghĩ, nói dùng một model riêng, nối với nhau bằng luồng dữ liệu (stream) để khâu sau bắt đầu ngay khi khâu trước còn đang chạy.

```mermaid
flowchart LR
    U(["Người dùng: trình duyệt, app, điện thoại, thiết bị"]) <-- âm thanh --> T["Truyền tải<br/>WebRTC, WebSocket, SIP"]
    T --> V[VAD và lọc nhiễu]
    V --> S[STT streaming]
    S --> D{Nhận biết lượt nói}
    D -- người dùng nói xong --> L[LLM và tool]
    L -- luồng chữ --> X[TTS streaming]
    X -- âm thanh --> T
    V -.->|"barge-in: người dùng nói chen ngang"| X
```

- **Truyền tải (transport)** đưa âm thanh đi và về. WebRTC lo phần mạng chập chờn và khử tiếng vọng cho trình duyệt và app; cuộc gọi điện thoại đi qua SIP hoặc một WebSocket truyền luồng âm thanh cuộc gọi. Xem [Telephony and transport](README.md#telephony-and-transport).
- **VAD (phát hiện giọng nói)** phân biệt tiếng người với khoảng lặng và tiếng ồn. Nó quyết định đoạn nào gửi sang STT, và nhận ra khi người dùng nói chen để agent dừng nói (barge-in).
- **STT (nhận dạng giọng nói)** chuyển lời nói thành chữ, tốt nhất là trả kết quả từng phần ngay khi người dùng còn đang nói.
- **Nhận biết lượt nói (turn detection)** quyết định người dùng đã nói xong chưa. Chờ một khoảng im lặng cố định thì hoặc chậm, hoặc cắt ngang người ta; các model hiểu ngữ nghĩa và ngữ điệu làm tốt hơn.
- **LLM** soạn câu trả lời và gọi tool. Đẩy chữ sang TTS theo từng câu ngay khi LLM sinh ra sẽ che được phần lớn độ trễ của nó.
- **TTS (tổng hợp giọng nói)** đọc câu trả lời. Thời gian đến âm thanh đầu tiên quan trọng hơn tổng thời gian tổng hợp.
- **Nhận dạng người nói (voiceprint)**, nếu cần, cho biết ai đang nói: để cá nhân hoá câu trả lời, bỏ qua giọng khác trong phòng, hoặc tách người nói trong cuộc họp.

Cách còn lại là **model speech-to-speech**: một model vừa nghe vừa nói trực tiếp. Nhanh hơn và giữ được sắc thái giọng, nhưng khó kiểm soát chính xác agent sẽ nói gì, và ít lựa chọn model và giọng hơn.

Độ trễ cộng dồn qua từng khâu, cộng thêm mạng. Hãy đo từ đầu đến cuối: từ lúc người dùng ngừng nói đến khi họ nghe thấy âm thanh đầu tiên. Công cụ đo nằm ở [Evaluation and benchmarks](README.md#evaluation-and-benchmarks).

## Bắt đầu từ đâu

Đây là những lựa chọn phổ biến để bắt đầu cho từng nhu cầu, không phải bảng xếp hạng. Mỗi tên dẫn tới project; cột cuối dẫn tới bảng có thêm lựa chọn khác.

| Bạn cần | Bắt đầu với | Xem thêm |
| :--- | :--- | :--- |
| Framework để xây agent | [Pipecat](https://github.com/pipecat-ai/pipecat) hoặc [LiveKit Agents](https://github.com/livekit/agents) | [Frameworks](README.md#frameworks) |
| Thử nhanh trên máy | [FastRTC](https://github.com/gradio-app/fastrtc) hoặc [Hugging Face speech-to-speech](https://github.com/huggingface/speech-to-speech) | [Starters and examples](README.md#starters-and-examples) |
| Phát hiện giọng nói (VAD) | [Silero VAD](https://github.com/snakers4/silero-vad) | [VAD](README.md#voice-activity-detection-and-audio-cleanup) |
| Nhận biết lượt nói | [Smart Turn](https://github.com/pipecat-ai/smart-turn) hoặc [LiveKit turn detector](https://huggingface.co/livekit/turn-detector) | [Turn detection](README.md#turn-detection) |
| STT chạy trên GPU của mình | [faster-whisper](https://github.com/SYSTRAN/faster-whisper) hoặc [Parakeet](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3) | [Speech-to-text](README.md#speech-to-text) |
| STT chạy trên thiết bị | [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx), [whisper.cpp](https://github.com/ggml-org/whisper.cpp) hoặc [Moonshine](https://github.com/moonshine-ai/moonshine) | [On-device runtimes](README.md#on-device-runtimes) |
| TTS chạy trên CPU | [Kokoro](https://github.com/hexgrad/kokoro) hoặc [Piper](https://github.com/OHF-Voice/piper1-gpl) | [Fast and streaming models](README.md#fast-and-streaming-models) |
| TTS có clone giọng | [Chatterbox](https://github.com/resemble-ai/chatterbox) hoặc [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) | [Expressive and voice-cloning models](README.md#expressive-and-voice-cloning-models) |
| Một model vừa nghe vừa nói | [OpenAI Realtime](https://developers.openai.com/api/docs/guides/realtime), [Gemini Live](https://aistudio.google.com/docs/live-api), hoặc [Moshi](https://github.com/kyutai-labs/moshi) nếu muốn tự host | [Speech-to-speech models](README.md#speech-to-speech-models) |
| Số điện thoại cho agent | [Twilio Media Streams](https://www.twilio.com/docs/voice/media-streams), hoặc [jambonz](https://github.com/jambonz/jambonz-feature-server) nếu muốn tự host | [Telephony and transport](README.md#telephony-and-transport) |
| Biết ai đang nói | [WeSpeaker](https://github.com/wenet-e2e/wespeaker) cho voiceprint, [pyannote.audio](https://github.com/pyannote/pyannote-audio) để tách người nói | [Speaker recognition](README.md#speaker-recognition-voiceprint) |
| Loa, đồ chơi hay robot dùng ESP32 | [XiaoZhi ESP32](https://github.com/78/xiaozhi-esp32) với [xiaozhi-esp32-server](https://github.com/xinnan-tech/xiaozhi-esp32-server) | [Devices and IoT](README.md#devices-and-iot) |
| Tiếng Việt | [PhoWhisper](https://huggingface.co/vinai/PhoWhisper-large) hoặc [VietASR](https://github.com/dangvansam/viet-asr) để nghe, [VieNeu-TTS](https://github.com/pnnbao97/VieNeu-TTS) để nói | [Giọng nói tiếng Việt](#giọng-nói-tiếng-việt) |
| Kiểm thử trước khi ra mắt | [τ²-bench](https://github.com/sierra-research/tau2-bench) để chấm nhiệm vụ, [voicetest](https://github.com/voicetestdev/voicetest) để giả lập cuộc gọi | [Evaluation and benchmarks](README.md#evaluation-and-benchmarks) |

## Các nhóm trong danh sách

Bảng đầy đủ của từng nhóm nằm ở bản tiếng Anh.

| Nhóm | Gồm những gì |
| :--- | :--- |
| [Frameworks](README.md#frameworks) | Framework để xây agent (Pipecat, LiveKit Agents, TEN, OpenAI Agents SDK…), nền tảng tự host thay cho Vapi/Retell, SDK phía client, ví dụ mẫu. |
| [Telephony and transport](README.md#telephony-and-transport) | Đưa âm thanh tới agent: máy chủ WebRTC, SIP, Asterisk, Twilio Media Streams. |
| [Voice activity detection](README.md#voice-activity-detection-and-audio-cleanup) | VAD, lọc nhiễu, tách giọng người gọi khỏi tiếng nền. |
| [Turn detection](README.md#turn-detection) | Model đoán người dùng đã nói xong chưa, thay cho việc chờ im lặng cố định. |
| [Speaker recognition](README.md#speaker-recognition-voiceprint) | Voiceprint, tách người nói (diarization), phát hiện giọng giả và watermark. |
| [Speech-to-text](README.md#speech-to-text) | Model ASR, server streaming, runtime chạy trên thiết bị. |
| [Text-to-speech](README.md#text-to-speech) | TTS nhanh và streaming, TTS biểu cảm và clone giọng, công cụ phục vụ (serving). |
| [Speech-to-speech models](README.md#speech-to-speech-models) | Model full-duplex vừa nghe vừa nói, và các API realtime thương mại. |
| [Wake word](README.md#wake-word) | Phát hiện từ đánh thức như "Hey…" trên máy chủ hoặc vi điều khiển. |
| [Devices and IoT](README.md#devices-and-iot) | Hệ sinh thái XiaoZhi ESP32, SDK cho vi điều khiển, đồ chơi AI, robot, thiết bị đeo, nhà thông minh. |
| [Voice for coding agents](README.md#voice-for-coding-agents) | Nói chuyện với Claude Code, Codex và các coding agent khác. |
| [Commercial speech APIs](README.md#commercial-speech-apis) | Dịch vụ STT, TTS và nền tảng voice agent trả phí. |
| [Evaluation and benchmarks](README.md#evaluation-and-benchmarks) | Đo độ trễ, tỉ lệ hoàn thành nhiệm vụ, chất lượng hội thoại. |
| [Learning resources](README.md#learning-resources) | Hướng dẫn, khoá học và bài viết chuyên sâu. |

## Giọng nói tiếng Việt

Model, dữ liệu và dịch vụ cho voice agent tiếng Việt. Đọc kỹ model card trước khi dùng cho mục đích thương mại: nhiều model tiếng Việt tốt nhất chỉ cho phép dùng phi thương mại.

Cột **Giấy phép** ghi giấy phép của code mà GitHub nhận diện được, hoặc giấy phép của weights nếu chặt hơn. "Not stated" là không ghi giấy phép, "Commercial" là dịch vụ trả phí.

### Nhận dạng giọng nói tiếng Việt

| Tên | Sao | Giấy phép | Mô tả |
| :--- | :--- | :--- | :--- |
| [PhoWhisper](https://huggingface.co/vinai/PhoWhisper-large) | Hugging Face | BSD-3-Clause | Whisper do VinAI fine-tune trên 844 giờ tiếng Việt nhiều vùng giọng. Có các cỡ từ tiny đến large. |
| [VietASR](https://github.com/dangvansam/viet-asr) | ![GitHub stars](https://badgen.net/github/stars/dangvansam/viet-asr) | Apache-2.0 | Zipformer transducer (86M) xuất luôn chữ hoa, dấu câu và chữ số trong một lượt. |
| [Gipformer](https://github.com/ggroup-ai-lab/gipformer) | ![GitHub stars](https://badgen.net/github/stars/ggroup-ai-lab/gipformer) | MIT | Zipformer transducer 68M, tối ưu cho âm thanh tổng đài nhiều nhiễu và giọng các vùng miền; đủ nhỏ để chạy trên thiết bị. |
| [Zipformer 30M RNNT (6000h)](https://huggingface.co/hynt/Zipformer-30M-RNNT-6000h) | Hugging Face | CC-BY-NC-ND-4.0 | Transducer nhỏ, hợp để chạy streaming, train trên 6.000 giờ tiếng Việt. |
| [ViStreamASR](https://github.com/nguyenvulebinh/ViStreamASR) | ![GitHub stars](https://badgen.net/github/stars/nguyenvulebinh/ViStreamASR) | Not stated | Nhận dạng tiếng Việt streaming theo thời gian thực. |
| [wav2vec2 Vietnamese 250h](https://huggingface.co/nguyenvulebinh/wav2vec2-base-vietnamese-250h) | Hugging Face | CC-BY-NC-4.0 | wav2vec 2.0 fine-tune trên 250 giờ tiếng Việt. |
| [QUAN-Transcribe](https://github.com/qnguyen3/QUAN-Transcribe) | ![GitHub stars](https://badgen.net/github/stars/qnguyen3/QUAN-Transcribe) | Not stated | ASR tiếng Việt tốc độ cao, dùng backbone EmbeddingGemma. |

### Tổng hợp giọng nói tiếng Việt

| Tên | Sao | Giấy phép | Mô tả |
| :--- | :--- | :--- | :--- |
| [VieNeu-TTS](https://github.com/pnnbao97/VieNeu-TTS) | ![GitHub stars](https://badgen.net/github/stars/pnnbao97/VieNeu-TTS) | Apache-2.0 | TTS tiếng Việt, clone giọng tức thì, chạy thời gian thực trên CPU; có bản GGUF cho thiết bị. |
| [F5-TTS Vietnamese](https://huggingface.co/hynt/F5-TTS-Vietnamese-ViVoice) | Hugging Face | CC-BY-NC-SA-4.0 | F5-TTS fine-tune trên bộ viVoice; clone giọng zero-shot tự nhiên. |
| [ZaloPay Vietnamese TTS](https://huggingface.co/zalopay/vietnamese-tts) | Hugging Face | CC-BY-4.0 | Model tiếng Việt dựa trên F5-TTS, do ZaloPay phát hành. |
| [VietTTS](https://github.com/dangvansam/viet-tts) | ![GitHub stars](https://badgen.net/github/stars/dangvansam/viet-tts) | Apache-2.0 | TTS tiếng Việt có clone giọng và API tương thích OpenAI. |
| [viXTTS](https://huggingface.co/capleaf/viXTTS) | Hugging Face | CPML | XTTS-v2 fine-tune cho tiếng Việt. Kế thừa giấy phép CPML nên không dùng thương mại được. |
| [IndexTTS-2 Vietnamese](https://huggingface.co/dinhthuan/index-tts-2-vietnamese) | Hugging Face | Apache-2.0 | IndexTTS-2 fine-tune cho tiếng Việt. |
| [vietTTS](https://github.com/NTT123/vietTTS) | ![GitHub stars](https://badgen.net/github/stars/NTT123/vietTTS) | MIT | TTS tiếng Việt đời đầu (duration model + HiFi-GAN); hữu ích để tham khảo. |

### Dữ liệu và benchmark tiếng Việt

| Tên | Sao | Giấy phép | Mô tả |
| :--- | :--- | :--- | :--- |
| [viVoice](https://huggingface.co/datasets/capleaf/viVoice) | Hugging Face | CC-BY-NC-SA-4.0 | Khoảng 1.000 giờ giọng nói tiếng Việt đã làm sạch, lấy từ YouTube, dùng để train TTS. |
| [PhoAudiobook](https://huggingface.co/datasets/thivux/phoaudiobook) | Hugging Face | Not stated | Kho sách nói tiếng Việt lớn, dùng cho TTS đoạn dài. |
| [Bud500](https://huggingface.co/datasets/linhtran92/viet_bud500) | Hugging Face | CC-BY-NC-SA-4.0 | Khoảng 500 giờ dữ liệu ASR tiếng Việt đa dạng. |
| [VLSP 2020 (100h)](https://huggingface.co/datasets/doof-ferb/vlsp2020_vinai_100h) | Hugging Face | CC-BY-4.0 | 100 giờ dữ liệu ASR tiếng Việt công bố cho VLSP 2020. |
| [VIVOS](https://huggingface.co/datasets/AILAB-VNUHCM/vivos) | Hugging Face | CC-BY-NC-SA-4.0 | Bộ dữ liệu đọc văn bản 15 giờ kinh điển của ĐHQG TP.HCM. |
| [VietMed](https://huggingface.co/datasets/leduckhai/VietMed) | Hugging Face | MIT | Dữ liệu nhận dạng giọng nói tiếng Việt trong lĩnh vực y tế. |
| [ViMD](https://huggingface.co/datasets/nguyendv02/ViMD_Dataset) | Hugging Face | CC-BY-NC-ND-4.0 | Giọng nói tiếng Việt đa phương ngữ, phủ cả 63 tỉnh thành. |
| [Common Voice (Vietnamese)](https://commonvoice.mozilla.org/vi) | – | CC0-1.0 | Bản ghi tiếng Việt do cộng đồng đóng góp, thuộc dự án Common Voice của Mozilla. |
| [Vietnam-Celeb](https://github.com/thanhpv2102/Vietnam-Celeb.Interspeech) | ![GitHub stars](https://badgen.net/github/stars/thanhpv2102/Vietnam-Celeb.Interspeech) | Not stated | Dữ liệu nhận dạng người nói: khoảng 87.000 câu nói tự nhiên, nhiều nhiễu, của 1.000 người, đủ ba vùng giọng chính (Interspeech 2023). |
| [VoxVietnam](https://huggingface.co/datasets/hustep-lab/VoxVietnam-Dataset) | Hugging Face | CC-BY-NC-4.0 | Dữ liệu nhận dạng người nói đa thể loại: khoảng 187.000 câu của 1.406 người. |
| [FLEURS](https://huggingface.co/datasets/google/fleurs) | Hugging Face | CC-BY-4.0 | Benchmark đa ngôn ngữ, có phần tiếng Việt (vi_vn). |
| [Vietnamese ASR leaderboard](https://huggingface.co/datasets/VietAudio-team/Vietnamese-asr-leaderboard) | Hugging Face | Apache-2.0 | Kết quả của các hệ thống ASR mở và thương mại trên các bộ test tiếng Việt. |

### Công cụ tiếng Việt

| Tên | Sao | Giấy phép | Mô tả |
| :--- | :--- | :--- | :--- |
| [wyoming-vietnamese](https://github.com/luuquangvu/wyoming-vietnamese) | ![GitHub stars](https://badgen.net/github/stars/luuquangvu/wyoming-vietnamese) | MIT | STT và TTS tiếng Việt cho Home Assistant qua giao thức Wyoming. |

### Dịch vụ thương mại trong nước

| Tên | Sao | Giấy phép | Mô tả |
| :--- | :--- | :--- | :--- |
| [FPT.AI](https://fpt.ai/) | – | Commercial | STT và TTS hỗ trợ giọng vùng miền, kèm nền tảng voice bot. |
| [Viettel AI](https://viettelai.vn/) | – | Commercial | STT, TTS và voice bot cho tổng đài. |
| [VNPT SmartVoice](https://smartvoice.vnpt.vn/en) | – | Commercial | STT, TTS và sinh trắc học giọng nói qua API và SDK. |
| [Vbee](https://vbee.vn/en) | – | Commercial | TTS với nhiều giọng tiếng Việt, có API. |
| [Zalo AI](https://ai.zalo.solutions/) | – | Commercial | TTS và ASR tiếng Việt của VNG. |

## Đóng góp

Rất hoan nghênh góp ý. Đọc [CONTRIBUTING.md](CONTRIBUTING.md) rồi mở pull request hoặc issue (viết tiếng Việt cũng được). Khi thêm một dòng vào mục tiếng Việt của [README.md](README.md), hãy thêm dòng tương ứng vào đây với mô tả tiếng Việt; nếu không tiện viết tiếng Việt, cứ chép mô tả tiếng Anh, người duy trì sẽ dịch sau.
