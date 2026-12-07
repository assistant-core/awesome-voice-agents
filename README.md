# Awesome Voice Agents [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> Open-source frameworks, models, tools and guides for building AI agents you can talk to, from phone bots to AI toys, robots and smart-home devices, including Vietnamese.

A voice agent listens, thinks and answers out loud quickly enough to feel like a conversation. Building one means more than an LLM: you need audio transport, voice activity detection, streaming speech recognition, turn detection, speech synthesis, interruption handling and a way to test it all. This list collects the open-source projects and services we found useful for each of those parts, with areas other lists skip: **[Vietnamese speech](#vietnamese-voice)**, **[devices and IoT](#devices-and-iot)** (XiaoZhi ESP32, AI toys, robots, wearables, smart home), and **[speaker recognition (voiceprint)](#speaker-recognition-voiceprint)**.

Every entry was checked before it went in: each GitHub repository exists under its current name and is not archived, and each Hugging Face model or dataset is live. A few projects without recent commits stay because they are still common references. Licences are mentioned when the model weights are more restrictive than the code. Maintained by [Assistant Core](https://github.com/assistant-core).

## Contents

- [How a voice agent works](#how-a-voice-agent-works)
- [Frameworks](#frameworks)
  - [Agent frameworks](#agent-frameworks)
  - [Self-hosted platforms](#self-hosted-platforms)
  - [Client SDKs and UI](#client-sdks-and-ui)
  - [Starters and examples](#starters-and-examples)
- [Telephony and transport](#telephony-and-transport)
- [Voice activity detection and audio cleanup](#voice-activity-detection-and-audio-cleanup)
- [Turn detection](#turn-detection)
- [Speaker recognition (voiceprint)](#speaker-recognition-voiceprint)
  - [Speaker verification and voiceprints](#speaker-verification-and-voiceprints)
  - [Speaker diarization](#speaker-diarization)
  - [Spoofing detection and watermarking](#spoofing-detection-and-watermarking)
  - [Speaker datasets](#speaker-datasets)
- [Speech-to-text](#speech-to-text)
  - [Models and toolkits](#models-and-toolkits)
  - [Streaming servers](#streaming-servers)
  - [On-device runtimes](#on-device-runtimes)
- [Text-to-speech](#text-to-speech)
  - [Fast and streaming models](#fast-and-streaming-models)
  - [Expressive and voice-cloning models](#expressive-and-voice-cloning-models)
  - [Serving](#serving)
- [Speech-to-speech models](#speech-to-speech-models)
  - [Full-duplex and speech-to-speech](#full-duplex-and-speech-to-speech)
  - [Commercial realtime APIs](#commercial-realtime-apis)
- [Wake word](#wake-word)
- [Devices and IoT](#devices-and-iot)
  - [XiaoZhi ecosystem](#xiaozhi-ecosystem)
  - [ESP32 and microcontroller SDKs](#esp32-and-microcontroller-sdks)
  - [AI toys and companions](#ai-toys-and-companions)
  - [Robots](#robots)
  - [Wearables](#wearables)
  - [Smart home](#smart-home)
  - [Desktops, phones and local servers](#desktops-phones-and-local-servers)
- [Vietnamese voice](#vietnamese-voice)
  - [Vietnamese speech-to-text](#vietnamese-speech-to-text)
  - [Vietnamese text-to-speech](#vietnamese-text-to-speech)
  - [Vietnamese datasets and benchmarks](#vietnamese-datasets-and-benchmarks)
  - [Vietnamese tools](#vietnamese-tools)
  - [Vietnamese commercial APIs](#vietnamese-commercial-apis)
- [Voice for coding agents](#voice-for-coding-agents)
- [Commercial speech APIs](#commercial-speech-apis)
  - [Hosted speech-to-text](#hosted-speech-to-text)
  - [Hosted text-to-speech](#hosted-text-to-speech)
  - [Voice agent platforms](#voice-agent-platforms)
- [Evaluation and benchmarks](#evaluation-and-benchmarks)
- [Learning resources](#learning-resources)
- [Related lists](#related-lists)
- [Contributing](#contributing)
- [License](#license)

## How a voice agent works

Most production agents are a **cascade**: separate models for hearing, thinking and speaking, connected by streams so each stage starts before the previous one finishes.

```mermaid
flowchart LR
    U(["User: browser, app, phone or device"]) <-- audio --> T["Transport<br/>WebRTC, WebSocket, SIP"]
    T --> V[VAD and noise suppression]
    V --> S[Streaming STT]
    S --> D{Turn detection}
    D -- user finished --> L[LLM and tools]
    L -- text stream --> X[Streaming TTS]
    X -- audio --> T
    V -.->|"barge-in: user talks over the agent"| X
```

- **Transport** carries audio both ways. WebRTC handles jitter and echo cancellation for browsers and apps; phone calls arrive over SIP or a media-stream WebSocket. See [Telephony and transport](#telephony-and-transport).
- **[VAD](#voice-activity-detection-and-audio-cleanup)** detects speech. It decides what to send to STT and notices when the user interrupts, so the agent can stop talking (barge-in).
- **[STT](#speech-to-text)** turns speech into text, ideally streaming partial results while the user is still talking.
- **[Turn detection](#turn-detection)** decides the user has finished. Waiting for a fixed silence feels slow or cuts people off; semantic and audio-based models do better.
- **LLM** writes the reply and calls tools. Streaming its tokens into TTS sentence by sentence hides most of its latency.
- **[TTS](#text-to-speech)** speaks the reply. Time to first audio matters more than total synthesis time.
- **[Speaker recognition](#speaker-recognition-voiceprint)** (optional) tells who is talking, so the agent can personalise answers, ignore other voices or label speakers in a meeting.

The alternative is a **[speech-to-speech model](#speech-to-speech-models)** that hears and speaks directly. It is faster and keeps tone of voice, but you get less control over exactly what is said, and fewer choices of model and voice.

Latency adds up across every stage, plus the network. Measure it end to end, from the moment the user stops speaking to the first audio they hear, and see [Evaluation and benchmarks](#evaluation-and-benchmarks) for tools that do it.

## Frameworks

Open-source code for building the agent itself: the loop that moves audio through speech recognition, an LLM and speech synthesis, handles interruptions and calls tools.

### Agent frameworks

| Name | Stars | Description |
| :--- | :--- | :--- |
| [Pipecat](https://github.com/pipecat-ai/pipecat) | ![GitHub stars](https://badgen.net/github/stars/pipecat-ai/pipecat) | Python framework for voice and multimodal agents built as a pipeline of frames. Dozens of STT, LLM, TTS and transport plugins; maintained by Daily. |
| [LiveKit Agents](https://github.com/livekit/agents) | ![GitHub stars](https://badgen.net/github/stars/livekit/agents) | Python framework for realtime agents that join LiveKit rooms over WebRTC. Built-in turn detection, telephony through LiveKit SIP and a large plugin set. |
| [LiveKit Agents JS](https://github.com/livekit/agents-js) | ![GitHub stars](https://badgen.net/github/stars/livekit/agents-js) | Node.js version of LiveKit Agents. |
| [TEN Framework](https://github.com/TEN-framework/ten-framework) | ![GitHub stars](https://badgen.net/github/stars/TEN-framework/ten-framework) | Graph-based framework for realtime voice, vision and avatar agents, backed by Agora. Ships its own VAD and turn-detection models. |
| [OpenAI Agents SDK (Python)](https://github.com/openai/openai-agents-python) | ![GitHub stars](https://badgen.net/github/stars/openai/openai-agents-python) | Multi-agent framework with a voice pipeline and Realtime API sessions, handoffs and guardrails. |
| [OpenAI Agents SDK (JS)](https://github.com/openai/openai-agents-js) | ![GitHub stars](https://badgen.net/github/stars/openai/openai-agents-js) | TypeScript version, including realtime voice agents in the browser over WebRTC. |
| [Google ADK](https://github.com/google/adk-python) | ![GitHub stars](https://badgen.net/github/stars/google/adk-python) | Google's Agent Development Kit; supports bidirectional audio streaming with the Gemini Live API. |
| [Stream Agents](https://github.com/GetStream/Agents) | ![GitHub stars](https://badgen.net/github/stars/GetStream/Agents) | Text, voice and video agents with a Go backend and SDKs for many platforms, running on Stream's edge network. Formerly Vision Agents. |
| [Qwen Audio Agent](https://github.com/QwenAudio/qwen-audio-agent) | ![GitHub stars](https://badgen.net/github/stars/QwenAudio/qwen-audio-agent) | Realtime voice runtime from the Qwen audio team that keeps an agent talking while it works on tools in the background. |
| [FastRTC](https://github.com/gradio-app/fastrtc) | ![GitHub stars](https://badgen.net/github/stars/gradio-app/fastrtc) | Turns a Python function into a realtime audio/video stream over WebRTC or WebSocket, with built-in pause detection and a Gradio UI. |
| [Hugging Face speech-to-speech](https://github.com/huggingface/speech-to-speech) | ![GitHub stars](https://badgen.net/github/stars/huggingface/speech-to-speech) | Modular VAD → STT → LLM → TTS pipeline that runs entirely on open models. |
| [Unmute](https://github.com/kyutai-labs/unmute) | ![GitHub stars](https://badgen.net/github/stars/kyutai-labs/unmute) | Wraps any text LLM with Kyutai's streaming STT and TTS to make a low-latency voice agent. |
| [RealtimeVoiceChat](https://github.com/KoljaB/RealtimeVoiceChat) | ![GitHub stars](https://badgen.net/github/stars/KoljaB/RealtimeVoiceChat) | Browser-to-Python stack for natural spoken conversation with local LLMs, built on RealtimeSTT and RealtimeTTS. |
| [NeMo Voice Agent](https://github.com/NVIDIA-NeMo/labs-Voice-Agent) | ![GitHub stars](https://badgen.net/github/stars/NVIDIA-NeMo/labs-Voice-Agent) | NVIDIA's open framework for building and evaluating voice agents on open models. |
| [Vocode](https://github.com/vocodedev/vocode-core) | ![GitHub stars](https://badgen.net/github/stars/vocodedev/vocode-core) | Early modular library for voice LLM agents over phone and Zoom. Little activity since 2024. |
| [ADK-Rust](https://github.com/zavora-ai/adk-rust) | ![GitHub stars](https://badgen.net/github/stars/zavora-ai/adk-rust) | Agent Development Kit in Rust with realtime voice support. |
| [flowcat](https://github.com/AreevAI/flowcat) | ![GitHub stars](https://badgen.net/github/stars/AreevAI/flowcat) | Native Rust runtime for realtime voice agents, shipped as a single self-hosted binary with in-process SIP/RTP; Pipecat-compatible pipeline. |
| [SLNG Unmute](https://github.com/slng-ai/unmute) | ![GitHub stars](https://badgen.net/github/stars/slng-ai/unmute) | Describe a voice agent once in YAML and compile it to Pipecat or LiveKit code you own. |
| [LLMRTC](https://github.com/llmrtc/llmrtc) | ![GitHub stars](https://badgen.net/github/stars/llmrtc/llmrtc) | TypeScript SDK for realtime voice and vision agents over WebRTC, with server-side VAD and barge-in. |

### Self-hosted platforms

Full products with a dashboard, phone numbers and workflow builders: open-source alternatives to hosted platforms such as Vapi and Retell.

| Name | Stars | Description |
| :--- | :--- | :--- |
| [Dograh](https://github.com/dograh-hq/dograh) | ![GitHub stars](https://badgen.net/github/stars/dograh-hq/dograh) | Visual drag-and-drop workflow builder for voice agents, with telephony, bring-your-own-keys and MCP support. |
| [Bolna](https://github.com/bolna-ai/bolna) | ![GitHub stars](https://badgen.net/github/stars/bolna-ai/bolna) | Voice agents defined in JSON config, with Twilio and Plivo telephony. |
| [Rapida](https://github.com/rapidaai/voice-ai) | ![GitHub stars](https://badgen.net/github/stars/rapidaai/voice-ai) | End-to-end orchestration platform connecting STT, LLM and TTS providers for production voice agents. |
| [Patter](https://github.com/PatterAI/Patter) | ![GitHub stars](https://badgen.net/github/stars/PatterAI/Patter) | Voice-AI SDK and platform for teams that want to own the stack. |
| [QuickVoice](https://github.com/allgpt-co/QuickVoice) | ![GitHub stars](https://badgen.net/github/stars/allgpt-co/QuickVoice) | Self-hostable platform for building and operating AI phone agents. |
| [AI Native Call Center](https://github.com/rasonyang/ai-native-callcenter) | ![GitHub stars](https://badgen.net/github/stars/rasonyang/ai-native-callcenter) | API-first AI call center on FreeSWITCH: AI answers calls on your SIP trunk with any realtime model, and humans can take over mid-call. |
| [EchoKit Server](https://github.com/second-state/echokit_server) | ![GitHub stars](https://badgen.net/github/stars/second-state/echokit_server) | Voice agent server that chains STT, LLM and TTS for EchoKit devices and other clients. GPL-3.0. |
| [feros](https://github.com/ferosai/feros) | ![GitHub stars](https://badgen.net/github/stars/ferosai/feros) | Voice agent runtime in Rust with a self-hosted control plane for telephony and integrations. |
| [Rasa](https://github.com/RasaHQ/rasa) | ![GitHub stars](https://badgen.net/github/stars/RasaHQ/rasa) | Long-standing open-source framework for text and voice assistants; its CALM engine combines LLMs with business logic. |

### Client SDKs and UI

| Name | Stars | Description |
| :--- | :--- | :--- |
| [Pipecat Client Web](https://github.com/pipecat-ai/pipecat-client-web) | ![GitHub stars](https://badgen.net/github/stars/pipecat-ai/pipecat-client-web) | Web SDK for connecting a browser to a Pipecat agent. |
| [Pipecat Voice UI Kit](https://github.com/pipecat-ai/voice-ui-kit) | ![GitHub stars](https://badgen.net/github/stars/pipecat-ai/voice-ui-kit) | React components, hooks and templates for voice apps. |
| [LiveKit Swift SDK](https://github.com/livekit/client-sdk-swift) | ![GitHub stars](https://badgen.net/github/stars/livekit/client-sdk-swift) | LiveKit client for iOS, macOS and visionOS; pairs with LiveKit Agents. SDKs for Android, Flutter, React Native and Unity are in the same org. |
| [Agents Kit](https://github.com/agents-ui/agents-kit) | ![GitHub stars](https://badgen.net/github/stars/agents-ui/agents-kit) | React components for voice agents on LiveKit, ElevenLabs and other providers. |
| [Live API Web Console](https://github.com/google-gemini/live-api-web-console) | ![GitHub stars](https://badgen.net/github/stars/google-gemini/live-api-web-console) | React starter for the Gemini Live API over WebSockets. |
| [OpenAI Realtime Console](https://github.com/openai/openai-realtime-console) | ![GitHub stars](https://badgen.net/github/stars/openai/openai-realtime-console) | React app for inspecting and debugging Realtime API sessions. |

### Starters and examples

| Name | Stars | Description |
| :--- | :--- | :--- |
| [Pipecat examples](https://github.com/pipecat-ai/pipecat-examples) | ![GitHub stars](https://badgen.net/github/stars/pipecat-ai/pipecat-examples) | Example apps covering phone bots, multimodal agents and deployment patterns. |
| [LiveKit agent starter](https://github.com/livekit-examples/agent-starter-python) | ![GitHub stars](https://badgen.net/github/stars/livekit-examples/agent-starter-python) | Complete Python starter for LiveKit Agents, with tests and a Dockerfile. |
| [OpenAI Realtime Agents](https://github.com/openai/openai-realtime-agents) | ![GitHub stars](https://badgen.net/github/stars/openai/openai-realtime-agents) | Agentic patterns such as handoffs and supervisor models on the Realtime API. |
| [Gemini Live API examples](https://github.com/google-gemini/gemini-live-api-examples) | ![GitHub stars](https://badgen.net/github/stars/google-gemini/gemini-live-api-examples) | Official examples for voice agents on the Gemini Live API. |
| [Twilio + OpenAI Realtime](https://github.com/twilio-samples/speech-assistant-openai-realtime-api-python) | ![GitHub stars](https://badgen.net/github/stars/twilio-samples/speech-assistant-openai-realtime-api-python) | Minimal phone assistant bridging Twilio Media Streams to the OpenAI Realtime API. |
| [Realtime phone agents course](https://github.com/neural-maze/realtime-phone-agents-course) | ![GitHub stars](https://badgen.net/github/stars/neural-maze/realtime-phone-agents-course) | Hands-on course on building phone agents with FastRTC and Twilio. |

## Telephony and transport

How audio gets to the agent: WebRTC for browsers and apps, SIP for the phone network.

| Name | Stars | Description |
| :--- | :--- | :--- |
| [LiveKit server](https://github.com/livekit/livekit) | ![GitHub stars](https://badgen.net/github/stars/livekit/livekit) | Open-source WebRTC SFU; the media server under LiveKit Agents, with SIP and egress add-ons. |
| [Pion WebRTC](https://github.com/pion/webrtc) | ![GitHub stars](https://badgen.net/github/stars/pion/webrtc) | Pure Go WebRTC implementation, used by many voice backends. |
| [jambonz](https://github.com/jambonz/jambonz-feature-server) | ![GitHub stars](https://badgen.net/github/stars/jambonz/jambonz-feature-server) | Open-source CPaaS for voice: SIP, call control and AI-agent integrations, self-hosted. |
| [Agent Voice Response](https://github.com/agentvoiceresponse/avr-infra) | ![GitHub stars](https://badgen.net/github/stars/agentvoiceresponse/avr-infra) | Docker setup that connects Asterisk to STT, LLM and TTS services for AI phone agents. |
| [AVA](https://github.com/hkjarral/AVA-AI-Voice-Agent-for-Asterisk) | ![GitHub stars](https://badgen.net/github/stars/hkjarral/AVA-AI-Voice-Agent-for-Asterisk) | AI voice agent for Asterisk/FreePBX over AudioSocket or RTP. |
| [rvoip](https://github.com/eisenzopf/rvoip) | ![GitHub stars](https://badgen.net/github/stars/eisenzopf/rvoip) | Rust SIP/VoIP stack covering SIP, WebRTC, SRTP and AI voice agents. |
| [VoiceBlender](https://github.com/VoiceBlender/voiceblender) | ![GitHub stars](https://badgen.net/github/stars/VoiceBlender/voiceblender) | SIP and WebRTC call control with mixing, recording and pluggable AI agents behind a REST API. |
| [sipgate SIP Stream Bridge](https://github.com/sipgate/sipgate-sip-stream-bridge) | ![GitHub stars](https://badgen.net/github/stars/sipgate/sipgate-sip-stream-bridge) | Speaks the Twilio Media Streams WebSocket protocol on plain SIP, so Twilio-targeted agents run on any SIP trunk. |
| [Twilio Media Streams](https://www.twilio.com/docs/voice/media-streams) | – | Streams raw call audio over WebSocket; the most common way to put an agent on a phone number. |

## Voice activity detection and audio cleanup

Voice activity detection (VAD) tells speech from silence and noise. It gates STT, starts barge-in, and feeds turn detection.

| Name | Stars | Description |
| :--- | :--- | :--- |
| [Silero VAD](https://github.com/snakers4/silero-vad) | ![GitHub stars](https://badgen.net/github/stars/snakers4/silero-vad) | Small, fast and accurate VAD; the default in most frameworks. MIT. |
| [TEN VAD](https://github.com/TEN-framework/ten-vad) | ![GitHub stars](https://badgen.net/github/stars/TEN-framework/ten-vad) | Low-latency frame-level streaming VAD from the TEN team. |
| [vad-web](https://github.com/ricky0123/vad) | ![GitHub stars](https://badgen.net/github/stars/ricky0123/vad) | Silero VAD in the browser and React Native via ONNX Runtime Web. |
| [py-webrtcvad](https://github.com/wiseman/py-webrtcvad) | ![GitHub stars](https://badgen.net/github/stars/wiseman/py-webrtcvad) | Python bindings for the classic WebRTC VAD. Fast but easily fooled by noise; unmaintained. |
| [SAA SDK](https://github.com/attenlabs/saa-sdk) | ![GitHub stars](https://badgen.net/github/stars/attenlabs/saa-sdk) | Detects whether speech is addressed to the device, so side conversations and the agent's own echo don't trigger it. Runs before STT. |
| [VoxLock](https://github.com/arbazsiddiqui/voxlock) | ![GitHub stars](https://badgen.net/github/stars/arbazsiddiqui/voxlock) | Isolates the caller's voice and removes other voices before STT. |
| [DeepFilterNet](https://github.com/Rikorose/DeepFilterNet) | ![GitHub stars](https://badgen.net/github/stars/Rikorose/DeepFilterNet) | Real-time speech enhancement and noise suppression for full-band audio. |
| [RNNoise](https://github.com/xiph/rnnoise) | ![GitHub stars](https://badgen.net/github/stars/xiph/rnnoise) | Tiny recurrent noise suppressor from Xiph; runs anywhere. |
| [Krisp](https://krisp.ai/) | – | Commercial noise and background-voice cancellation, with a server SDK for voice agents. |

## Turn detection

Deciding when the user has finished speaking. A fixed silence timeout either cuts people off or feels slow; these models use the words, the audio, or both.

| Name | Stars | Description |
| :--- | :--- | :--- |
| [Smart Turn](https://github.com/pipecat-ai/smart-turn) | ![GitHub stars](https://badgen.net/github/stars/pipecat-ai/smart-turn) | Open audio-based end-of-turn model from Pipecat; small enough for CPU. BSD-2-Clause. |
| [LiveKit turn detector](https://huggingface.co/livekit/turn-detector) | Hugging Face | Text-based end-of-utterance model used by LiveKit Agents; open weights under the LiveKit Model License. |
| [TEN Turn Detection](https://github.com/TEN-framework/ten-turn-detection) | ![GitHub stars](https://badgen.net/github/stars/TEN-framework/ten-turn-detection) | LLM-based classifier that labels an utterance finished, unfinished or a request to wait. |
| [DuplexJev](https://github.com/adventists-ai/duplexjev) | ![GitHub stars](https://badgen.net/github/stars/adventists-ai/duplexjev) | Large (27B) speech decision model for full-duplex agents, served with vLLM. Apache-2.0. |
| [LiveKit docs: turn detection](https://docs.livekit.io/agents/logic/turns/turn-detector/) | – | How VAD, STT endpointing and the turn-detector model combine, with tuning advice. |

## Speaker recognition (voiceprint)

Telling who is speaking. Agents use it to greet a known user, answer only the device owner and ignore the TV, or label speakers in a meeting. A voiceprint should not be the only check before a sensitive action: the voice-cloning models in [Text-to-speech](#text-to-speech) can fool many of them, so pair it with spoofing detection or a second factor.

### Speaker verification and voiceprints

| Name | Stars | Description |
| :--- | :--- | :--- |
| [WeSpeaker](https://github.com/wenet-e2e/wespeaker) | ![GitHub stars](https://badgen.net/github/stars/wenet-e2e/wespeaker) | Toolkit for training and serving speaker embeddings (ResNet, ECAPA-TDNN, CAM++), with pretrained models; pyannote uses its embeddings. Apache-2.0. |
| [3D-Speaker](https://github.com/modelscope/3D-Speaker) | ![GitHub stars](https://badgen.net/github/stars/modelscope/3D-Speaker) | Speaker verification, identification and diarization with CAM++ and ERes2Net models; strong on Chinese. Apache-2.0. |
| [SpeechBrain ECAPA-TDNN](https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb) | Hugging Face | The most widely used open speaker-embedding model, trained on VoxCeleb. Apache-2.0. |
| [NVIDIA TitaNet-Large](https://huggingface.co/nvidia/speakerverification_en_titanet_large) | Hugging Face | Speaker embedding model from NeMo for verification and diarization. CC-BY-4.0. |
| [ReDimNet2](https://github.com/PalabraAI/redimnet2) | ![GitHub stars](https://badgen.net/github/stars/PalabraAI/redimnet2) | Speaker verification models scaled on many corpora, with pretrained weights. MIT. |
| [ReDimNet](https://github.com/IDRnD/redimnet) | ![GitHub stars](https://badgen.net/github/stars/IDRnD/redimnet) | Compact, accurate speaker embedding models from ID R&D, in sizes down to about 1M parameters. MIT. |
| [Alkove](https://github.com/alkove-ai/alkove) | ![GitHub stars](https://badgen.net/github/stars/alkove-ai/alkove) | On-device voiceprints, wake words, VAD and voice isolation for the browser, Python, Android and iOS. Code and weights Apache-2.0. |
| [voiceprint-api](https://github.com/xinnan-tech/voiceprint-api) | ![GitHub stars](https://badgen.net/github/stars/xinnan-tech/voiceprint-api) | 3D-Speaker HTTP service that tells the XiaoZhi server which enrolled person is talking. |
| [VoiceprintRecognition-Pytorch](https://github.com/yeyupiaoling/VoiceprintRecognition-Pytorch) | ![GitHub stars](https://badgen.net/github/stars/yeyupiaoling/VoiceprintRecognition-Pytorch) | Train and run ECAPA-TDNN, CAM++, ERes2Net and other voiceprint models, with enrollment and recognition scripts (docs in Chinese). Apache-2.0. |
| [Picovoice Eagle](https://github.com/Picovoice/eagle) | ![GitHub stars](https://badgen.net/github/stars/Picovoice/eagle) | Commercial on-device speaker recognition engine, free for personal use. |
| [Resemblyzer](https://github.com/resemble-ai/Resemblyzer) | ![GitHub stars](https://badgen.net/github/stars/resemble-ai/Resemblyzer) | Simple voice comparison with d-vectors. No longer developed; useful for quick experiments. |

### Speaker diarization

Who spoke when, for multi-party calls and meetings. Streaming models can label speakers live.

| Name | Stars | Description |
| :--- | :--- | :--- |
| [pyannote.audio](https://github.com/pyannote/pyannote-audio) | ![GitHub stars](https://badgen.net/github/stars/pyannote/pyannote-audio) | The standard open diarization toolkit. Code MIT; the community-1 pipeline is CC-BY-4.0 behind a Hugging Face access form. |
| [Nemotron 3 Diarization](https://huggingface.co/nvidia/Nemotron-3-Diarization) | Hugging Face | Streaming and offline diarization for up to eight speakers, with buffers down to 80 ms. OpenMDW-1.1. |
| [Streaming Sortformer](https://huggingface.co/nvidia/diar_streaming_sortformer_4spk-v2) | Hugging Face | NVIDIA's streaming diarization model for up to four speakers. CC-BY-4.0. |
| [DiariZen](https://github.com/BUTSpeechFIT/DiariZen) | ![GitHub stars](https://badgen.net/github/stars/BUTSpeechFIT/DiariZen) | WavLM-based pipeline from Brno University of Technology, among the most accurate open systems. Code MIT; the pretrained weights are CC-BY-NC. |
| [diart](https://github.com/juanmc2005/diart) | ![GitHub stars](https://badgen.net/github/stars/juanmc2005/diart) | Real-time streaming diarization built on pyannote models. |
| [MOSS-Transcribe-Diarize](https://github.com/OpenMOSS/MOSS-Transcribe-Diarize) | ![GitHub stars](https://badgen.net/github/stars/OpenMOSS/MOSS-Transcribe-Diarize) | 0.9B model that transcribes long audio in 50+ languages with speaker labels and timestamps. Apache-2.0. |
| [whisper-diarization](https://github.com/MahmoudAshraf97/whisper-diarization) | ![GitHub stars](https://badgen.net/github/stars/MahmoudAshraf97/whisper-diarization) | Offline Whisper transcription with speaker labels. |
| [Picovoice Falcon](https://github.com/Picovoice/falcon) | ![GitHub stars](https://badgen.net/github/stars/Picovoice/falcon) | Commercial on-device speaker diarization. |
| [pyannoteAI](https://www.pyannote.ai/) | – | Hosted diarization and voiceprint API from the pyannote authors. |

### Spoofing detection and watermarking

Detect synthetic or replayed voices, and mark your own agent's audio so it can be recognised later.

| Name | Stars | Description |
| :--- | :--- | :--- |
| [DeepFense](https://github.com/Yaselley/deepfense-framework) | ![GitHub stars](https://badgen.net/github/stars/Yaselley/deepfense-framework) | Modular toolkit for audio deepfake detection, with 100+ recipes combining SSL front ends (wav2vec 2.0, WavLM, Whisper) and back ends such as AASIST. Apache-2.0. |
| [AASIST](https://github.com/clovaai/aasist) | ![GitHub stars](https://badgen.net/github/stars/clovaai/aasist) | Widely used anti-spoofing baseline from the ASVspoof challenges. Not updated since 2023. |
| [SSL anti-spoofing](https://github.com/TakHemlata/SSL_Anti-spoofing) | ![GitHub stars](https://badgen.net/github/stars/TakHemlata/SSL_Anti-spoofing) | wav2vec 2.0 XLS-R front end with AASIST, a strong reference detector. Not updated since 2023. |
| [Speech DeepFake Arena](https://huggingface.co/spaces/Speech-Arena-2025/Speech-DF-Arena) | – | Leaderboard comparing deepfake detectors on many public test sets. |
| [ASVspoof](https://www.asvspoof.org/) | – | Challenge series and datasets for spoofing-robust speaker verification. |
| [AudioSeal](https://github.com/facebookresearch/audioseal) | ![GitHub stars](https://badgen.net/github/stars/facebookresearch/audioseal) | Watermarks generated speech and finds it again down to the segment, with a fast detector. MIT. |
| [Perth](https://github.com/resemble-ai/Perth) | ![GitHub stars](https://badgen.net/github/stars/resemble-ai/Perth) | Neural audio watermarker that Chatterbox applies to its output. MIT. |
| [audiowmark](https://github.com/swesterfeld/audiowmark) | ![GitHub stars](https://badgen.net/github/stars/swesterfeld/audiowmark) | Robust classic audio watermarking tool. GPL-3.0. |
| [Pindrop](https://www.pindrop.com/) | – | Commercial voice authentication and deepfake detection for call centres. |

### Speaker datasets

| Name | Stars | Description |
| :--- | :--- | :--- |
| [VoxCeleb](https://www.robots.ox.ac.uk/~vgg/data/voxceleb/) | – | The standard benchmark for speaker recognition: over 7,000 celebrities from YouTube interviews. |

## Speech-to-text

For agents, streaming matters as much as accuracy: partial results while the user speaks and a fast final result when they stop.

### Models and toolkits

| Name | Stars | Description |
| :--- | :--- | :--- |
| [Whisper](https://github.com/openai/whisper) | ![GitHub stars](https://badgen.net/github/stars/openai/whisper) | OpenAI's multilingual ASR model; the base for many of the projects below. Not streaming by design. |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | ![GitHub stars](https://badgen.net/github/stars/SYSTRAN/faster-whisper) | Whisper on CTranslate2: several times faster with less memory. |
| [WhisperX](https://github.com/m-bain/whisperX) | ![GitHub stars](https://badgen.net/github/stars/m-bain/whisperX) | Whisper with word-level timestamps and speaker diarization. |
| [NVIDIA Parakeet TDT 0.6B v3](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3) | Hugging Face | Fast, accurate ASR for 25 European languages, with timestamps. CC-BY-4.0. |
| [NVIDIA NeMo](https://github.com/NVIDIA-NeMo/Speech) | ![GitHub stars](https://badgen.net/github/stars/NVIDIA-NeMo/Speech) | Toolkit behind the Parakeet and Canary ASR models, with training and streaming inference. |
| [Qwen3-ASR](https://github.com/QwenLM/Qwen3-ASR) | ![GitHub stars](https://badgen.net/github/stars/QwenLM/Qwen3-ASR) | Multilingual ASR models from the Qwen team. Apache-2.0. |
| [Kyutai STT](https://github.com/kyutai-labs/delayed-streams-modeling) | ![GitHub stars](https://badgen.net/github/stars/kyutai-labs/delayed-streams-modeling) | Streaming STT (and TTS) built for realtime use, with semantic VAD. |
| [Moonshine](https://github.com/moonshine-ai/moonshine) | ![GitHub stars](https://badgen.net/github/stars/moonshine-ai/moonshine) | Very fast ASR for edge devices; compute scales with audio length instead of a fixed 30 s window. |
| [SenseVoice](https://github.com/QwenAudio/SenseVoice) | ![GitHub stars](https://badgen.net/github/stars/QwenAudio/SenseVoice) | Fast multilingual ASR with emotion and audio-event tags; strong on Chinese, Japanese and Korean. |
| [FunASR](https://github.com/modelscope/FunASR) | ![GitHub stars](https://badgen.net/github/stars/modelscope/FunASR) | Industrial ASR toolkit with streaming Paraformer, VAD and punctuation models. |
| [Vosk](https://github.com/alphacep/vosk-api) | ![GitHub stars](https://badgen.net/github/stars/alphacep/vosk-api) | Offline ASR for 20+ languages on Raspberry Pi, Android and iOS. Small models, modest accuracy. |
| [Voxtral](https://mistral.ai/news/voxtral/) | – | Mistral's open-weight audio LLMs for transcription and spoken Q&A. Apache-2.0. |
| [Distil-Whisper](https://github.com/huggingface/distil-whisper) | ![GitHub stars](https://badgen.net/github/stars/huggingface/distil-whisper) | Distilled Whisper: much faster, near the original accuracy for English. |

### Streaming servers

| Name | Stars | Description |
| :--- | :--- | :--- |
| [WhisperLiveKit](https://github.com/QuentinFuxa/WhisperLiveKit) | ![GitHub stars](https://badgen.net/github/stars/QuentinFuxa/WhisperLiveKit) | Local realtime STT server with streaming policies, diarization and a web UI. |
| [WhisperLive](https://github.com/collabora/WhisperLive) | ![GitHub stars](https://badgen.net/github/stars/collabora/WhisperLive) | Near-live Whisper transcription over WebSockets, with faster-whisper and TensorRT backends. |
| [whisper_streaming](https://github.com/ufal/whisper_streaming) | ![GitHub stars](https://badgen.net/github/stars/ufal/whisper_streaming) | Reference implementation of the local-agreement policy for streaming Whisper. |
| [RealtimeSTT](https://github.com/KoljaB/RealtimeSTT) | ![GitHub stars](https://badgen.net/github/stars/KoljaB/RealtimeSTT) | Low-latency STT library with VAD and wake word built in. |
| [Speaches](https://github.com/speaches-ai/speaches) | ![GitHub stars](https://badgen.net/github/stars/speaches-ai/speaches) | OpenAI-API-compatible server for faster-whisper, Kokoro and Piper, including a realtime endpoint. |

### On-device runtimes

| Name | Stars | Description |
| :--- | :--- | :--- |
| [whisper.cpp](https://github.com/ggml-org/whisper.cpp) | ![GitHub stars](https://badgen.net/github/stars/ggml-org/whisper.cpp) | Whisper in C/C++; runs on CPUs, Apple Silicon, Android and in WebAssembly. |
| [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) | ![GitHub stars](https://badgen.net/github/stars/k2-fsa/sherpa-onnx) | Offline STT, TTS, VAD, wake word and diarization on ONNX Runtime, for every platform including Raspberry Pi and RISC-V. |
| [transcribe.cpp](https://github.com/handy-computer/transcribe.cpp) | ![GitHub stars](https://badgen.net/github/stars/handy-computer/transcribe.cpp) | ggml inference for 16+ speech-to-text model families. |
| [audio.cpp](https://github.com/0xShug0/audio.cpp) | ![GitHub stars](https://badgen.net/github/stars/0xShug0/audio.cpp) | Pure C++ ggml engine for TTS, STT, VAD and voice conversion models. |
| [FluidAudio](https://github.com/FluidInference/FluidAudio) | ![GitHub stars](https://badgen.net/github/stars/FluidInference/FluidAudio) | Swift package running STT, TTS, VAD and diarization models on Core ML. |
| [speech-swift](https://github.com/soniqo/speech-swift) | ![GitHub stars](https://badgen.net/github/stars/soniqo/speech-swift) | ASR, TTS, VAD and diarization for Apple Silicon on MLX and Core ML. |
| [mlx-audio](https://github.com/Neywa-Labs/mlx-audio) | ![GitHub stars](https://badgen.net/github/stars/Neywa-Labs/mlx-audio) | TTS, STT and speech-to-speech on Apple's MLX. |

## Text-to-speech

For agents, look at time to first audio, streaming input (start speaking before the LLM has finished), and the licence of the weights, which is often stricter than the code's.

### Fast and streaming models

| Name | Stars | Description |
| :--- | :--- | :--- |
| [Kokoro](https://github.com/hexgrad/kokoro) | ![GitHub stars](https://badgen.net/github/stars/hexgrad/kokoro) | 82M-parameter TTS with quality far above its size; runs in real time on CPU. Apache-2.0. |
| [Chatterbox](https://github.com/resemble-ai/chatterbox) | ![GitHub stars](https://badgen.net/github/stars/resemble-ai/chatterbox) | Expressive TTS with zero-shot voice cloning and emotion control. MIT. |
| [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) | ![GitHub stars](https://badgen.net/github/stars/QwenLM/Qwen3-TTS) | Multilingual streaming TTS with voice cloning and voice design. Apache-2.0. |
| [CosyVoice](https://github.com/QwenAudio/CosyVoice) | ![GitHub stars](https://badgen.net/github/stars/QwenAudio/CosyVoice) | Multilingual streaming TTS with low first-packet latency. Apache-2.0. |
| [Pocket TTS](https://github.com/kyutai-labs/pocket-tts) | ![GitHub stars](https://badgen.net/github/stars/kyutai-labs/pocket-tts) | Small TTS from Kyutai that runs in real time on CPU. |
| [KittenTTS](https://github.com/KittenML/KittenTTS) | ![GitHub stars](https://badgen.net/github/stars/KittenML/KittenTTS) | Tiny TTS (and now ASR) models for CPU and edge devices. Apache-2.0. |
| [NeuTTS](https://github.com/neuphonic/neutts) | ![GitHub stars](https://badgen.net/github/stars/neuphonic/neutts) | On-device TTS with instant voice cloning; GGUF builds run on phones. |
| [Vui](https://github.com/fluxions-ai/vui) | ![GitHub stars](https://badgen.net/github/stars/fluxions-ai/vui) | Small conversational TTS trained on real conversations; streams on CPU and ships with a reference voice assistant. |
| [Orpheus TTS](https://github.com/canopyai/Orpheus-TTS) | ![GitHub stars](https://badgen.net/github/stars/canopyai/Orpheus-TTS) | Llama-based TTS with emotion tags and streaming. Apache-2.0. |
| [MOSS-TTS](https://github.com/OpenMOSS/MOSS-TTS) | ![GitHub stars](https://badgen.net/github/stars/OpenMOSS/MOSS-TTS) | Model family for long-form speech, dialogue and real-time streaming TTS. Apache-2.0. |
| [Piper](https://github.com/OHF-Voice/piper1-gpl) | ![GitHub stars](https://badgen.net/github/stars/OHF-Voice/piper1-gpl) | Fast local TTS used by Home Assistant; dozens of languages, runs on a Raspberry Pi. GPL-3.0 (the older MIT repo is archived). |
| [RealtimeTTS](https://github.com/KoljaB/RealtimeTTS) | ![GitHub stars](https://badgen.net/github/stars/KoljaB/RealtimeTTS) | Low-latency wrapper that streams text into many TTS engines. |

### Expressive and voice-cloning models

| Name | Stars | Description |
| :--- | :--- | :--- |
| [OmniVoice](https://github.com/k2-fsa/OmniVoice) | ![GitHub stars](https://badgen.net/github/stars/k2-fsa/OmniVoice) | Zero-shot voice-cloning TTS for 600+ languages. Apache-2.0. |
| [VoxCPM](https://github.com/OpenBMB/VoxCPM) | ![GitHub stars](https://badgen.net/github/stars/OpenBMB/VoxCPM) | Tokenizer-free multilingual TTS with voice design and cloning. Apache-2.0. |
| [VibeVoice](https://github.com/microsoft/VibeVoice) | ![GitHub stars](https://badgen.net/github/stars/microsoft/VibeVoice) | Microsoft's open voice models for long-form, multi-speaker speech and realtime streaming TTS. MIT. |
| [F5-TTS](https://github.com/SWivid/F5-TTS) | ![GitHub stars](https://badgen.net/github/stars/SWivid/F5-TTS) | Flow-matching zero-shot TTS. Code MIT; the base weights are CC-BY-NC. |
| [Fish Speech](https://github.com/fishaudio/fish-speech) | ![GitHub stars](https://badgen.net/github/stars/fishaudio/fish-speech) | Multilingual TTS with strong voice cloning. Weights under a non-commercial licence. |
| [IndexTTS](https://github.com/index-tts/index-tts) | ![GitHub stars](https://badgen.net/github/stars/index-tts/index-tts) | Zero-shot TTS with duration and emotion control, from bilibili. Custom licence. |
| [Dia](https://github.com/nari-labs/dia) | ![GitHub stars](https://badgen.net/github/stars/nari-labs/dia) | Generates realistic two-speaker dialogue, including laughs and pauses, in one pass. Apache-2.0. |
| [Sesame CSM](https://github.com/SesameAILabs/csm) | ![GitHub stars](https://badgen.net/github/stars/SesameAILabs/csm) | Conversational speech model that uses the dialogue context to choose prosody. Apache-2.0. |
| [Higgs Audio](https://github.com/boson-ai/higgs-audio) | ![GitHub stars](https://badgen.net/github/stars/boson-ai/higgs-audio) | Large text-audio foundation model for expressive speech and multi-speaker dialogue. Weights under a custom Boson AI licence. |
| [Zonos](https://github.com/Zyphra/Zonos) | ![GitHub stars](https://badgen.net/github/stars/Zyphra/Zonos) | Expressive TTS trained on 200k hours, with emotion and rate control. Apache-2.0. |
| [ChatTTS](https://github.com/2noise/ChatTTS) | ![GitHub stars](https://badgen.net/github/stars/2noise/ChatTTS) | Conversational TTS for Chinese and English. Code AGPL-3.0, weights non-commercial. |
| [Coqui TTS (Idiap fork)](https://github.com/idiap/coqui-ai-TTS) | ![GitHub stars](https://badgen.net/github/stars/idiap/coqui-ai-TTS) | Maintained fork of Coqui TTS, home of XTTS-v2. XTTS weights use the non-commercial CPML. |

### Serving

| Name | Stars | Description |
| :--- | :--- | :--- |
| [Chatterbox TTS API](https://github.com/travisvn/chatterbox-tts-api) | ![GitHub stars](https://badgen.net/github/stars/travisvn/chatterbox-tts-api) | OpenAI-compatible local API for Chatterbox. AGPL-3.0. |
| [faster-qwen3-tts](https://github.com/andimarafioti/faster-qwen3-tts) | ![GitHub stars](https://badgen.net/github/stars/andimarafioti/faster-qwen3-tts) | Real-time streaming inference for Qwen3-TTS. |
| [SGLang-Omni](https://github.com/sgl-project/sglang-omni) | ![GitHub stars](https://badgen.net/github/stars/sgl-project/sglang-omni) | High-throughput serving runtime for omni and speech models. |

## Speech-to-speech models

One model listens and speaks directly, without a separate STT → LLM → TTS chain. That cuts latency and keeps tone of voice, at the cost of less control over what the agent says.

### Full-duplex and speech-to-speech

| Name | Stars | Description |
| :--- | :--- | :--- |
| [Moshi](https://github.com/kyutai-labs/moshi) | ![GitHub stars](https://badgen.net/github/stars/kyutai-labs/moshi) | Full-duplex speech-text model from Kyutai: listens and speaks at the same time, with about 200 ms latency. |
| [MoshiRAG](https://github.com/kyutai-labs/moshi-rag) | ![GitHub stars](https://badgen.net/github/stars/kyutai-labs/moshi-rag) | Moshi with asynchronous knowledge retrieval to improve factuality. |
| [PersonaPlex](https://github.com/NVIDIA/personaplex) | ![GitHub stars](https://badgen.net/github/stars/NVIDIA/personaplex) | NVIDIA's full-duplex speech-to-speech model with controllable voice and role. Weights under the NVIDIA Open Model License. |
| [Qwen3-Omni](https://github.com/QwenLM/Qwen3-Omni) | ![GitHub stars](https://badgen.net/github/stars/QwenLM/Qwen3-Omni) | End-to-end omni-modal model (text, audio, image, video) with streaming speech output. Apache-2.0. |
| [MiniCPM-o](https://github.com/OpenBMB/MiniCPM-V) | ![GitHub stars](https://badgen.net/github/stars/OpenBMB/MiniCPM-V) | 8B omni model for vision and speech with live streaming; small enough for local devices. |
| [Step-Audio 2](https://github.com/stepfun-ai/Step-Audio2) | ![GitHub stars](https://badgen.net/github/stars/stepfun-ai/Step-Audio2) | End-to-end speech-to-speech model from StepFun with paralinguistic understanding and tool calling. |
| [Ultravox](https://github.com/fixie-ai/ultravox) | ![GitHub stars](https://badgen.net/github/stars/fixie-ai/ultravox) | Multimodal LLM that takes speech directly, without a separate STT step; open weights on Llama and Gemma. |
| [Kimi-Audio](https://github.com/MoonshotAI/Kimi-Audio) | ![GitHub stars](https://badgen.net/github/stars/MoonshotAI/Kimi-Audio) | 7B audio foundation model for ASR, audio understanding and voice chat. |
| [GLM-4-Voice](https://github.com/zai-org/GLM-4-Voice) | ![GitHub stars](https://badgen.net/github/stars/zai-org/GLM-4-Voice) | End-to-end Chinese-English voice chat model from Zhipu. |
| [Mini-Omni2](https://github.com/gpt-omni/mini-omni2) | ![GitHub stars](https://badgen.net/github/stars/gpt-omni/mini-omni2) | Small open model with vision, speech and duplex interaction. |

### Commercial realtime APIs

| Name | Stars | Description |
| :--- | :--- | :--- |
| [OpenAI Realtime API](https://developers.openai.com/api/docs/guides/realtime) | – | Speech-to-speech over WebRTC, WebSocket or SIP, with tool calling. |
| [Gemini Live API](https://aistudio.google.com/docs/live-api) | – | Low-latency bidirectional voice and video with native audio and tool use. |
| [Amazon Nova Sonic](https://aws.amazon.com/nova/models/) | – | Speech-to-speech model on Bedrock. |
| [Hume EVI](https://www.hume.ai/) | – | Speech-to-speech interface that responds to the user's tone of voice. |
| [Ultravox Realtime](https://www.ultravox.ai/) | – | Hosted Ultravox with telephony. |

## Wake word

| Name | Stars | Description |
| :--- | :--- | :--- |
| [openWakeWord](https://github.com/dscripka/openWakeWord) | ![GitHub stars](https://badgen.net/github/stars/dscripka/openWakeWord) | Open wake-word detection, trainable on synthetic speech. Apache-2.0. |
| [microWakeWord](https://github.com/kahrendt/microWakeWord) | ![GitHub stars](https://badgen.net/github/stars/kahrendt/microWakeWord) | Wake-word training framework for microcontrollers; used by ESPHome voice devices. |
| [Porcupine](https://github.com/Picovoice/porcupine) | ![GitHub stars](https://badgen.net/github/stars/Picovoice/porcupine) | Commercial on-device wake-word engine, free for personal use. |
| [ESP-SR](https://github.com/espressif/esp-sr) | ![GitHub stars](https://badgen.net/github/stars/espressif/esp-sr) | Espressif's speech library: WakeNet wake words, MultiNet commands and an audio front end. |

## Devices and IoT

Voice agents in hardware: AI toys and companions, desktop robots (embodied AI), wearables, smart speakers and other smart-home and IoT devices (AIoT). Most designs keep the microphone, wake word, echo cancellation and audio codec on the device and stream audio to a server that runs STT, the LLM and TTS (or a speech-to-speech model). The device then exposes its hardware (volume, lights, servos, camera) as tools the LLM can call, increasingly over MCP.

### XiaoZhi ecosystem

[XiaoZhi](https://github.com/78/xiaozhi-esp32) is the most widely used open firmware for ESP32 voice assistants, and other projects reuse its protocol. How the pieces fit:

- **Device:** wakes on a keyword with ESP-SR, encodes speech as Opus (16 kHz, 60 ms frames) and streams it over **WebSocket** or **MQTT + UDP**. Boards with hardware echo cancellation support full-duplex conversation, so the user can interrupt.
- **Server:** receives the audio, runs a cascade or a realtime model, and streams Opus back with JSON messages for the transcript, subtitles and the face to show (`stt`, `tts`, `llm` with an emotion).
- **Device MCP:** the firmware is an MCP server. The backend calls `tools/list` and `tools/call` over the same connection to turn the volume, move servos or take a photo.
- **Cloud MCP endpoint:** tools on your computer or server connect to an MCP endpoint, so the LLM can also send email, search a knowledge base or control a smart home.
- **OTA endpoint:** on boot the device fetches its WebSocket or MQTT address, activation code and firmware updates from an HTTP endpoint, which is how you point it at a self-hosted server.

| Name | Stars | Description |
| :--- | :--- | :--- |
| [XiaoZhi guides](https://docs.xiaozhi.me/en/) | – | Official documentation: flashing firmware, breadboard builds and the console at xiaozhi.me. |
| [XiaoZhi ESP32](https://github.com/78/xiaozhi-esp32) | ![GitHub stars](https://badgen.net/github/stars/78/xiaozhi-esp32) | MIT firmware for ESP32, C3, C5, C6, S3 and P4: offline wake word, WebSocket or MQTT + UDP transport, full-duplex on boards with echo cancellation, device-side MCP, speaker ID with 3D-Speaker, screens, cameras and 4G. Over 130 boards, including the Otto and ElectronBot robots and the ESP-Hi robot dog. |
| [WebSocket protocol](https://github.com/78/xiaozhi-esp32/blob/main/docs/websocket.md) | – | The device–server protocol: hello handshake, Opus audio frames, listen/stt/tts/llm messages and MCP payloads. The starting point for writing a compatible server or client. |
| [Device MCP guide](https://github.com/78/xiaozhi-esp32/blob/main/docs/mcp-usage.md) | – | How to register tools on the device (`AddTool`, user-only tools) and how the backend discovers and calls them. |
| [Custom board guide](https://github.com/78/xiaozhi-esp32/blob/main/docs/custom-board.md) | – | How to add your own hardware: audio codec, display, buttons and LEDs. |
| [xiaozhi-esp32-server](https://github.com/xinnan-tech/xiaozhi-esp32-server) | ![GitHub stars](https://badgen.net/github/stars/xinnan-tech/xiaozhi-esp32-server) | The most complete self-hosted server (Python, with a Java/Vue management console): pluggable ASR, LLM, vision LLM and TTS, multi-user voiceprint recognition, memory, RAGFlow knowledge base, MCP endpoint and MQTT + UDP gateway. Docs mainly in Chinese. |
| [xiaozhi-esp32-server-java](https://github.com/joey-zhou/xiaozhi-esp32-server-java) | ![GitHub stars](https://badgen.net/github/stars/joey-zhou/xiaozhi-esp32-server-java) | Java server and management platform: device monitoring, custom voices, role switching and conversation history. |
| [xiaozhi-esp32-server-golang](https://github.com/hackers365/xiaozhi-esp32-server-golang) | ![GitHub stars](https://badgen.net/github/stars/hackers365/xiaozhi-esp32-server-golang) | Go server with WebSocket and MQTT + UDP, voiceprint recognition, voice cloning, knowledge base and remote MCP. |
| [xiaozhi-server-go](https://github.com/AnimeAIChat/xiaozhi-server-go) | ![GitHub stars](https://badgen.net/github/stars/AnimeAIChat/xiaozhi-server-go) | Another Go implementation of the XiaoZhi server. |
| [xiaozhi-mqtt-gateway](https://github.com/78/xiaozhi-mqtt-gateway) | ![GitHub stars](https://badgen.net/github/stars/78/xiaozhi-mqtt-gateway) | MQTT + UDP gateway that load-balances devices across WebSocket backends. |
| [py-xiaozhi](https://github.com/huangjunsen0406/py-xiaozhi) | ![GitHub stars](https://badgen.net/github/stars/huangjunsen0406/py-xiaozhi) | Python client that turns a desktop or Linux board into a XiaoZhi device, with MCP tools and IoT control. |
| [xiaozhi-android-client](https://github.com/TOM88812/xiaozhi-android-client) | ![GitHub stars](https://badgen.net/github/stars/TOM88812/xiaozhi-android-client) | Flutter voice client for Android and iOS that speaks the XiaoZhi protocol. |
| [xiaozhi-ios](https://github.com/goodko/xiaozhi-ios) | ![GitHub stars](https://badgen.net/github/stars/goodko/xiaozhi-ios) | SwiftUI client with a Live2D avatar, realtime voice and MCP tools. |
| [xiaozhi-linux](https://github.com/100askTeam/xiaozhi-linux) | ![GitHub stars](https://badgen.net/github/stars/100askTeam/xiaozhi-linux) | XiaoZhi client for embedded Linux boards. |
| [xiaozhi-sf32](https://github.com/78/xiaozhi-sf32) | ![GitHub stars](https://badgen.net/github/stars/78/xiaozhi-sf32) | XiaoZhi on SiFli SF32 Bluetooth chips. |
| [solution-xiaozhiAI](https://github.com/QuecPython/solution-xiaozhiAI) | ![GitHub stars](https://badgen.net/github/stars/QuecPython/solution-xiaozhiAI) | XiaoZhi on Quectel 4G modules with QuecPython. |
| [mcp-calculator](https://github.com/78/mcp-calculator) | ![GitHub stars](https://badgen.net/github/stars/78/mcp-calculator) | Sample that connects local MCP tools to a XiaoZhi MCP endpoint over WebSocket. |
| [mcp-endpoint-server](https://github.com/xinnan-tech/mcp-endpoint-server) | ![GitHub stars](https://badgen.net/github/stars/xinnan-tech/mcp-endpoint-server) | Self-hosted MCP endpoint, so your own tools can register with a self-hosted XiaoZhi server. |
| [xiaozhi-mcphub](https://github.com/huangjunsen0406/xiaozhi-mcphub) | ![GitHub stars](https://badgen.net/github/stars/huangjunsen0406/xiaozhi-mcphub) | MCP bridge that connects many MCP servers to XiaoZhi. |
| [ha-mcp-for-xiaozhi](https://github.com/c1pher-cn/ha-mcp-for-xiaozhi) | ![GitHub stars](https://badgen.net/github/stars/c1pher-cn/ha-mcp-for-xiaozhi) | Home Assistant integration that exposes your home to XiaoZhi as MCP tools. |
| [xiaozhi-esphome](https://github.com/RealDeco/xiaozhi-esphome) | ![GitHub stars](https://badgen.net/github/stars/RealDeco/xiaozhi-esphome) | ESPHome configs that turn XiaoZhi hardware into Home Assistant voice satellites. |
| [xiaozhi-hub-server](https://github.com/justhalfbit/xiaozhi-hub-server) | ![GitHub stars](https://badgen.net/github/stars/justhalfbit/xiaozhi-hub-server) | Voice hub that routes requests by name to Claude Code or different LLMs, with a management console. |
| [xiaozhi-assets-generator](https://github.com/78/xiaozhi-assets-generator) | ![GitHub stars](https://badgen.net/github/stars/78/xiaozhi-assets-generator) | Web tool for custom wake words, fonts, emoji and backgrounds. |

### ESP32 and microcontroller SDKs

| Name | Stars | Description |
| :--- | :--- | :--- |
| [LiveKit ESP32 SDK](https://github.com/livekit/client-sdk-esp32) | ![GitHub stars](https://badgen.net/github/stars/livekit/client-sdk-esp32) | Puts an ESP32-S3 or P4 in a LiveKit room to talk to LiveKit Agents. Developer preview. |
| [Pipecat ESP32](https://github.com/pipecat-ai/pipecat-esp32) | ![GitHub stars](https://badgen.net/github/stars/pipecat-ai/pipecat-esp32) | Pipecat client SDK for ESP32 over WebRTC. |
| [OpenAI Realtime Embedded](https://github.com/openai/openai-realtime-embedded) | ![GitHub stars](https://badgen.net/github/stars/openai/openai-realtime-embedded) | Realtime API on microcontrollers over WebRTC. |
| [ESP WebRTC Solution](https://github.com/espressif/esp-webrtc-solution) | ![GitHub stars](https://badgen.net/github/stars/espressif/esp-webrtc-solution) | Espressif's WebRTC stack for ESP32, with demos for the OpenAI Realtime API and Agora voice agents. |
| [EchoKit Box](https://github.com/second-state/echokit_box) | ![GitHub stars](https://badgen.net/github/stars/second-state/echokit_box) | ESP32 firmware for the EchoKit voice device; pairs with EchoKit Server. GPL-3.0. |
| [ESP-ADF](https://github.com/espressif/esp-adf) | ![GitHub stars](https://badgen.net/github/stars/espressif/esp-adf) | Espressif's audio framework: codecs, pipelines and echo cancellation. |
| [ESP-Skainet](https://github.com/espressif/esp-skainet) | ![GitHub stars](https://badgen.net/github/stars/espressif/esp-skainet) | Espressif's offline voice assistant reference. |
| [ESP-BOX](https://github.com/espressif/esp-box) | ![GitHub stars](https://badgen.net/github/stars/espressif/esp-box) | Espressif's ESP32-S3-BOX development kit, with microphones, speaker and screen: a common first target for XiaoZhi and other voice firmware. |
| [StackFlow](https://github.com/m5stack/StackFlow) | ![GitHub stars](https://badgen.net/github/stars/m5stack/StackFlow) | M5Stack's on-device AI framework (ASR, LLM, TTS) for its LLM modules. |
| [TuyaOpen](https://github.com/tuya/TuyaOpen) | ![GitHub stars](https://badgen.net/github/stars/tuya/TuyaOpen) | Tuya's open AI + IoT SDK for its T-series chips and ESP32: wake word, ASR, TTS and LLM agents, with Tuya Cloud for remote control and OTA. |

### AI toys and companions

Talking plush toys, desk companions and kids' devices. Most stream to a cloud model; check what audio leaves the device and who stores it before building one for children.

| Name | Stars | Description |
| :--- | :--- | :--- |
| [ElatoAI](https://github.com/akdeb/ElatoAI) | ![GitHub stars](https://badgen.net/github/stars/akdeb/ElatoAI) | ESP32 firmware and server for AI toys and companions on OpenAI, Gemini, ElevenLabs and other realtime APIs. |
| [OpenToys](https://github.com/akdeb/OpenToys) | ![GitHub stars](https://badgen.net/github/stars/akdeb/OpenToys) | Local-first AI toys and companions: an ESP32 talks to models running on your own Mac. |
| [FoloToy self-hosting](https://github.com/FoloToy/folotoy-server-self-hosting) | ![GitHub stars](https://badgen.net/github/stars/FoloToy/folotoy-server-self-hosting) | Configs for running the server behind FoloToy's AI toys yourself, with your own STT, LLM and TTS. GPL-3.0. |

### Robots

Desktop and companion robots, where the agent also moves: the LLM calls tools for motors, expressions and the camera.

| Name | Stars | Description |
| :--- | :--- | :--- |
| [Reachy Mini conversation app](https://github.com/pollen-robotics/reachy_mini_conversation_app) | ![GitHub stars](https://badgen.net/github/stars/pollen-robotics/reachy_mini_conversation_app) | Realtime voice and vision for the Reachy Mini desktop robot, with personality-aware tools and choreographed motion. Apache-2.0. |
| [Reachy Mini SDK](https://github.com/pollen-robotics/reachy_mini) | ![GitHub stars](https://badgen.net/github/stars/pollen-robotics/reachy_mini) | Python SDK for Pollen Robotics and Hugging Face's open-source desktop robot. |
| [Reachy Mini talks with an open realtime voice](https://pollen-robotics.com/reachy-mini/blog/open-realtime-voice/) | – | How Pollen moved the conversation app to an open speech-to-speech stack. |
| [StackChan (M5Stack)](https://github.com/m5stack/StackChan) | ![GitHub stars](https://badgen.net/github/stars/m5stack/StackChan) | Official firmware, app and server for M5Stack's CoreS3-based desktop robot with an AI agent, expressions and two servos. |
| [Stack-chan](https://github.com/stack-chan/stack-chan) | ![GitHub stars](https://badgen.net/github/stars/stack-chan/stack-chan) | The original community M5Stack robot, programmed in JavaScript. |
| [AI Stack-chan Ex](https://github.com/ronron-gh/AI_StackChan_Ex) | ![GitHub stars](https://badgen.net/github/stars/ronron-gh/AI_StackChan_Ex) | Stack-chan firmware with many AI and speech services and YAML configuration (docs in Japanese). |
| [stackchan-mcp](https://github.com/kisaragi-mochi/stackchan-mcp) | ![GitHub stars](https://badgen.net/github/stars/kisaragi-mochi/stackchan-mcp) | MCP gateway that lets any MCP client move, see through and speak with a StackChan running XiaoZhi. |
| [Otto + XiaoZhi](https://github.com/txp666/ottodiy-docs) | ![GitHub stars](https://badgen.net/github/stars/txp666/ottodiy-docs) | Docs for the open Otto walking robot driven by XiaoZhi voice and MCP. |
| [wire-pod](https://github.com/kercre123/wire-pod) | ![GitHub stars](https://badgen.net/github/stars/kercre123/wire-pod) | Free server that brings voice commands back to Anki Vector robots, with optional LLM answers. |

### Wearables

| Name | Stars | Description |
| :--- | :--- | :--- |
| [Omi](https://github.com/BasedHardware/omi) | ![GitHub stars](https://badgen.net/github/stars/BasedHardware/omi) | Open-source AI wearable (nRF pendant firmware, ESP32-S3 glasses) and apps that transcribe conversations into searchable memory, with an API and MCP server. MIT. |

### Smart home

| Name | Stars | Description |
| :--- | :--- | :--- |
| [Home Assistant Assist](https://www.home-assistant.io/voice_control/) | – | Local voice control with pluggable STT, TTS and LLM conversation agents. |
| [Home Assistant Voice PE](https://github.com/esphome/home-assistant-voice-pe) | ![GitHub stars](https://badgen.net/github/stars/esphome/home-assistant-voice-pe) | ESPHome firmware for the open Home Assistant Voice Preview Edition speaker. |
| [Wyoming protocol](https://github.com/OHF-Voice/wyoming) | ![GitHub stars](https://badgen.net/github/stars/OHF-Voice/wyoming) | Simple peer-to-peer protocol that connects wake word, STT and TTS services to Home Assistant. |
| [Linux Voice Assistant](https://github.com/OHF-Voice/linux-voice-assistant) | ![GitHub stars](https://badgen.net/github/stars/OHF-Voice/linux-voice-assistant) | Voice satellite for Home Assistant on Linux using the ESPHome protocol. |
| [OpenVoiceOS](https://github.com/OpenVoiceOS/ovos-core) | ![GitHub stars](https://badgen.net/github/stars/OpenVoiceOS/ovos-core) | Open voice assistant platform, successor to Mycroft. |

### Desktops, phones and local servers

| Name | Stars | Description |
| :--- | :--- | :--- |
| [RunAnywhere](https://github.com/RunanywhereAI/runanywhere-sdks) | ![GitHub stars](https://badgen.net/github/stars/RunanywhereAI/runanywhere-sdks) | SDKs for running STT, LLM and TTS locally on iOS, Android and desktop. |
| [Izwi](https://github.com/izwi-ai/izwi) | ![GitHub stars](https://badgen.net/github/stars/izwi-ai/izwi) | Local STT, TTS, voice cloning and voice chat behind an OpenAI-compatible API. |
| [Parlor](https://github.com/fikrikarim/parlor) | ![GitHub stars](https://badgen.net/github/stars/fikrikarim/parlor) | On-device realtime multimodal voice assistant. |
| [AIRI](https://github.com/moeru-ai/airi) | ![GitHub stars](https://badgen.net/github/stars/moeru-ai/airi) | Self-hosted AI companion with realtime voice chat and Live2D/VRM avatars. |

## Vietnamese voice

Models, data and services for Vietnamese agents. Check each model card before commercial use: several of the best Vietnamese models are non-commercial.

### Vietnamese speech-to-text

| Name | Stars | Description |
| :--- | :--- | :--- |
| [PhoWhisper](https://huggingface.co/vinai/PhoWhisper-large) | Hugging Face | Whisper fine-tuned by VinAI on 844 hours of Vietnamese across accents. Sizes from tiny to large. BSD-3-Clause. |
| [VietASR](https://github.com/dangvansam/viet-asr) | ![GitHub stars](https://badgen.net/github/stars/dangvansam/viet-asr) | Zipformer transducer (86M) that outputs casing, punctuation and numbers in one pass. Apache-2.0. |
| [Gipformer](https://github.com/ggroup-ai-lab/gipformer) | ![GitHub stars](https://badgen.net/github/stars/ggroup-ai-lab/gipformer) | 68M Zipformer transducer tuned for noisy call-center audio across regional accents; small enough for on-device use. MIT. |
| [Zipformer 30M RNNT (6000h)](https://huggingface.co/hynt/Zipformer-30M-RNNT-6000h) | Hugging Face | Small streaming-friendly transducer trained on 6,000 hours of Vietnamese. CC-BY-NC-ND. |
| [ViStreamASR](https://github.com/nguyenvulebinh/ViStreamASR) | ![GitHub stars](https://badgen.net/github/stars/nguyenvulebinh/ViStreamASR) | Realtime streaming Vietnamese ASR. |
| [wav2vec2 Vietnamese 250h](https://huggingface.co/nguyenvulebinh/wav2vec2-base-vietnamese-250h) | Hugging Face | wav2vec 2.0 fine-tuned on 250 hours of Vietnamese. CC-BY-NC. |
| [QUAN-Transcribe](https://github.com/qnguyen3/QUAN-Transcribe) | ![GitHub stars](https://badgen.net/github/stars/qnguyen3/QUAN-Transcribe) | Fast Vietnamese ASR on an EmbeddingGemma backbone. |

### Vietnamese text-to-speech

| Name | Stars | Description |
| :--- | :--- | :--- |
| [VieNeu-TTS](https://github.com/pnnbao97/VieNeu-TTS) | ![GitHub stars](https://badgen.net/github/stars/pnnbao97/VieNeu-TTS) | Vietnamese TTS with instant voice cloning that runs in real time on CPU; GGUF builds for devices. Apache-2.0. |
| [F5-TTS Vietnamese](https://huggingface.co/hynt/F5-TTS-Vietnamese-ViVoice) | Hugging Face | F5-TTS fine-tuned on the viVoice dataset; natural zero-shot cloning. CC-BY-NC-SA. |
| [ZaloPay Vietnamese TTS](https://huggingface.co/zalopay/vietnamese-tts) | Hugging Face | F5-TTS-based Vietnamese model from ZaloPay. CC-BY-4.0. |
| [VietTTS](https://github.com/dangvansam/viet-tts) | ![GitHub stars](https://badgen.net/github/stars/dangvansam/viet-tts) | Vietnamese TTS with voice cloning and an OpenAI-compatible API. Apache-2.0. |
| [viXTTS](https://huggingface.co/capleaf/viXTTS) | Hugging Face | XTTS-v2 fine-tuned for Vietnamese. Inherits the non-commercial CPML licence. |
| [IndexTTS-2 Vietnamese](https://huggingface.co/dinhthuan/index-tts-2-vietnamese) | Hugging Face | IndexTTS-2 fine-tuned for Vietnamese. |
| [vietTTS](https://github.com/NTT123/vietTTS) | ![GitHub stars](https://badgen.net/github/stars/NTT123/vietTTS) | Early Vietnamese TTS (duration model + HiFi-GAN); useful as a reference. |

### Vietnamese datasets and benchmarks

| Name | Stars | Description |
| :--- | :--- | :--- |
| [viVoice](https://huggingface.co/datasets/capleaf/viVoice) | Hugging Face | About 1,000 hours of cleaned Vietnamese speech from YouTube for TTS. CC-BY-NC-SA. |
| [PhoAudiobook](https://huggingface.co/datasets/thivux/phoaudiobook) | Hugging Face | Large Vietnamese audiobook corpus for long-form TTS. |
| [Bud500](https://huggingface.co/datasets/linhtran92/viet_bud500) | Hugging Face | About 500 hours of diverse Vietnamese ASR data. CC-BY-NC-SA. |
| [VLSP 2020 (100h)](https://huggingface.co/datasets/doof-ferb/vlsp2020_vinai_100h) | Hugging Face | 100 hours of Vietnamese ASR data released for VLSP 2020. CC-BY-4.0. |
| [VIVOS](https://huggingface.co/datasets/AILAB-VNUHCM/vivos) | Hugging Face | Classic 15-hour read-speech corpus from VNU-HCM. CC-BY-NC-SA. |
| [VietMed](https://huggingface.co/datasets/leduckhai/VietMed) | Hugging Face | Vietnamese medical speech recognition dataset. MIT. |
| [ViMD](https://huggingface.co/datasets/nguyendv02/ViMD_Dataset) | Hugging Face | Multi-dialect Vietnamese speech covering all 63 provinces. CC-BY-NC-ND. |
| [Common Voice (Vietnamese)](https://commonvoice.mozilla.org/vi) | – | Crowd-sourced Vietnamese recordings from Mozilla. CC0. |
| [Vietnam-Celeb](https://github.com/thanhpv2102/Vietnam-Celeb.Interspeech) | ![GitHub stars](https://badgen.net/github/stars/thanhpv2102/Vietnam-Celeb.Interspeech) | Speaker recognition dataset: about 87,000 noisy, spontaneous utterances from 1,000 speakers across the three main dialects (Interspeech 2023). |
| [VoxVietnam](https://huggingface.co/datasets/hustep-lab/VoxVietnam-Dataset) | Hugging Face | Multi-genre speaker recognition dataset: about 187,000 utterances from 1,406 speakers. CC-BY-NC-4.0. |
| [FLEURS](https://huggingface.co/datasets/google/fleurs) | Hugging Face | Multilingual benchmark with a Vietnamese (vi_vn) split. CC-BY-4.0. |
| [Vietnamese ASR leaderboard](https://huggingface.co/datasets/VietAudio-team/Vietnamese-asr-leaderboard) | Hugging Face | Results of open and commercial ASR systems on Vietnamese test sets. |

### Vietnamese tools

| Name | Stars | Description |
| :--- | :--- | :--- |
| [wyoming-vietnamese](https://github.com/luuquangvu/wyoming-vietnamese) | ![GitHub stars](https://badgen.net/github/stars/luuquangvu/wyoming-vietnamese) | Vietnamese STT and TTS for Home Assistant over the Wyoming protocol. |

### Vietnamese commercial APIs

| Name | Stars | Description |
| :--- | :--- | :--- |
| [FPT.AI](https://fpt.ai/) | – | STT and TTS with regional accents, plus a voice bot platform. |
| [Viettel AI](https://viettelai.vn/) | – | STT, TTS and call-center voice bots. |
| [VNPT SmartVoice](https://smartvoice.vnpt.vn/en) | – | STT, TTS and voice biometrics via API and SDK. |
| [Vbee](https://vbee.vn/en) | – | TTS with many Vietnamese voices and an API. |
| [Zalo AI](https://ai.zalo.solutions/) | – | Vietnamese TTS and ASR from VNG. |

## Voice for coding agents

Talk to Claude Code, Codex and other coding agents, and hear them answer.

| Name | Stars | Description |
| :--- | :--- | :--- |
| [VoiceMode](https://github.com/mbailey/voicemode) | ![GitHub stars](https://badgen.net/github/stars/mbailey/voicemode) | MCP server for two-way voice conversations with Claude Code, using local or cloud STT and TTS. |
| [Heard](https://github.com/heardlabs/heard) | ![GitHub stars](https://badgen.net/github/stars/heardlabs/heard) | Reads a coding agent's progress aloud as short spoken notifications on macOS, with local Kokoro voices. |
| [mcp-tts](https://github.com/blacktop/mcp-tts) | ![GitHub stars](https://badgen.net/github/stars/blacktop/mcp-tts) | MCP server that speaks text through system, OpenAI, ElevenLabs or Google voices. |
| [mcp-server-whisper](https://github.com/arcaputo3/mcp-server-whisper) | ![GitHub stars](https://badgen.net/github/stars/arcaputo3/mcp-server-whisper) | MCP server for transcribing audio with OpenAI. |
| [Handy](https://github.com/cjpais/Handy) | ![GitHub stars](https://badgen.net/github/stars/cjpais/Handy) | Offline, open-source push-to-talk dictation app for desktop, built on Whisper and Parakeet. |
| [Voicebox](https://github.com/jamiepine/voicebox) | ![GitHub stars](https://badgen.net/github/stars/jamiepine/voicebox) | Open-source voice studio for cloning voices, dictation and speech generation. |

## Commercial speech APIs

Hosted STT and TTS commonly plugged into the frameworks above. The list is not exhaustive and not an endorsement.

### Hosted speech-to-text

| Name | Stars | Description |
| :--- | :--- | :--- |
| [Deepgram](https://deepgram.com/) | – | Streaming STT (Nova, Flux with built-in end-of-turn detection) and TTS. |
| [AssemblyAI](https://www.assemblyai.com/) | – | Streaming STT with turn detection, plus a voice agent API. |
| [Speechmatics](https://www.speechmatics.com/) | – | Multilingual realtime STT and the Flow conversational API. |
| [Soniox](https://soniox.com/) | – | Realtime multilingual STT, TTS and translation in one API, including Vietnamese. |
| [Gladia](https://www.gladia.io/) | – | Realtime multilingual STT with code-switching. |
| [Azure AI Speech](https://azure.microsoft.com/en-us/products/ai-services/ai-speech) | – | STT, TTS and custom neural voices from Microsoft. |
| [Google Cloud Speech-to-Text](https://cloud.google.com/speech-to-text) | – | Chirp models for streaming and batch STT. |

### Hosted text-to-speech

| Name | Stars | Description |
| :--- | :--- | :--- |
| [ElevenLabs](https://elevenlabs.io/) | – | Expressive TTS and voice cloning, plus a conversational agents platform. |
| [Cartesia](https://www.cartesia.ai/) | – | Low-latency streaming TTS (Sonic) and STT, built for agents. |

### Voice agent platforms

| Name | Stars | Description |
| :--- | :--- | :--- |
| [Vapi](https://vapi.ai/) | – | Developer platform for phone and web voice agents. |
| [Retell AI](https://www.retellai.com/) | – | Platform for phone agents with its own turn-taking model. |
| [Bland](https://www.bland.ai/) | – | Enterprise phone agents. |

## Evaluation and benchmarks

Measure what users feel: time to first audio, interruptions handled, tasks completed. Tool-call accuracy alone does not tell you that.

| Name | Stars | Description |
| :--- | :--- | :--- |
| [τ²-bench](https://github.com/sierra-research/tau2-bench) | ![GitHub stars](https://badgen.net/github/stars/sierra-research/tau2-bench) | Tool-use tasks with simulated users and verifiable outcomes, including a full-duplex voice mode. |
| [EVA](https://github.com/ServiceNow/eva) | ![GitHub stars](https://badgen.net/github/stars/ServiceNow/eva) | Scores task accuracy and spoken-conversation quality over complete voice-agent interactions. |
| [voicetest](https://github.com/voicetestdev/voicetest) | ![GitHub stars](https://badgen.net/github/stars/voicetestdev/voicetest) | Test harness that imports agents from Retell, Vapi, Bland and LiveKit and runs simulated calls judged by LLMs. |
| [Coval benchmarks](https://github.com/coval-ai/benchmarks) | ![GitHub stars](https://badgen.net/github/stars/coval-ai/benchmarks) | Reproducible latency and accuracy benchmarks for TTS, STT and speech-to-speech providers. |
| [Open ASR Leaderboard](https://github.com/huggingface/open_asr_leaderboard) | ![GitHub stars](https://badgen.net/github/stars/huggingface/open_asr_leaderboard) | Code behind the Hugging Face Open ASR Leaderboard ([live board](https://huggingface.co/spaces/hf-audio/open_asr_leaderboard)). |
| [TTS Arena](https://huggingface.co/spaces/TTS-AGI/TTS-Arena-V2) | – | Blind pairwise voting on TTS models and services. |

## Learning resources

| Name | Stars | Description |
| :--- | :--- | :--- |
| [Voice AI & Voice Agents: an illustrated primer](https://voiceaiandvoiceagents.com/) | – | Long, practical guide to the whole stack: latency, turn detection, telephony, evaluation. |
| [Pipecat docs](https://docs.pipecat.ai/) | – | Guides on pipelines, interruptions, function calling and deployment. |
| [LiveKit Agents docs](https://docs.livekit.io/agents/) | – | Guides on turn detection, telephony and deploying agents. |
| [Hugging Face Audio Course](https://huggingface.co/learn/audio-course) | – | Free course on audio ML: ASR, TTS, audio classification. |
| [Turn detection and endpointing (AssemblyAI)](https://www.assemblyai.com/blog/turn-detection-endpointing-voice-agent) | – | How endpointing methods compare and where each fails. |
| [Using a transformer for end-of-turn detection (LiveKit)](https://blog.livekit.io/using-a-transformer-to-improve-end-of-turn-detection/) | – | The design behind LiveKit's turn-detector model. |
| [Realtime API on ESP32 (OpenAI Cookbook)](https://developers.openai.com/cookbook/examples/voice_solutions/running_realtime_api_speech_on_esp32_arduino_edge_runtime_elatoai) | – | Walkthrough of a speech-to-speech agent on an ESP32. |
| [voiceai notes](https://github.com/mahimairaja/voiceai) | ![GitHub stars](https://badgen.net/github/stars/mahimairaja/voiceai) | Notes and links for people building voice agents. |

## Related lists

| Name | Stars | Description |
| :--- | :--- | :--- |
| [speech-trident](https://github.com/ga642381/speech-trident) | ![GitHub stars](https://badgen.net/github/stars/ga642381/speech-trident) | Speech and audio LLMs, representation learning and codec models. |
| [awesome-voice-conversion](https://github.com/JeffC0628/awesome-voice-conversion) | ![GitHub stars](https://badgen.net/github/stars/JeffC0628/awesome-voice-conversion) | Voice conversion projects and communities. |
| [awesome-diarization](https://github.com/wq2012/awesome-diarization) | ![GitHub stars](https://badgen.net/github/stars/wq2012/awesome-diarization) | Speaker diarization papers, libraries and datasets. |
| [awesome-ai-agents](https://github.com/e2b-dev/awesome-ai-agents) | ![GitHub stars](https://badgen.net/github/stars/e2b-dev/awesome-ai-agents) | AI agents in general. |
| [whobot-ai/awesome-voice-agents](https://github.com/whobot-ai/awesome-voice-agents) | ![GitHub stars](https://badgen.net/github/stars/whobot-ai/awesome-voice-agents) | A broader voice agent list in English and Chinese, and the inspiration for this one. |

## Contributing

Suggestions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md), then open a pull request or an issue. Each entry needs a working link, a one-line description in your own words, and a clear connection to building voice agents.

## License

[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](https://creativecommons.org/publicdomain/zero/1.0/)

To the extent possible under law, the contributors have waived all copyright and related rights to this list. See [LICENSE](LICENSE).
