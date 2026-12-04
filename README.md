[![PyPi (PrivyLayer-txt)](https://shields.io)](https://pypi.org/project/privylayer/)
[![PyPi (PrivyLayer-images)](https://shields.io)](https://pypi.org/project/privylayer-images/)

🔐 PrivyLayer / PrivyLayer-Images

### Privacy Infrastructure for AI Systems — Protect Sensitive Data Before It Reaches the LLM.

**PrivyLayer is an open-source privacy layer designed to protect sensitive information in AI-powered applications through reversible text masking and irreversible visual sanitization.**

As AI adoption grows, applications increasingly send user information to external Large Language Models (LLMs) and Vision-Language Models (VLMs). This information may contain personally identifiable information (PII), financial information, identity documents, and other confidential data.

PrivyLayer introduces a localized privacy buffer between user data and AI systems, allowing developers to sanitize sensitive information before external processing.

**Protect the data. Preserve the context. Use AI without unnecessarily exposing private information.**

---

## 🚀 1. Overview

PrivyLayer is a lightweight Python privacy toolkit consisting of two complementary components:

| Component | Package | Purpose |
|---|---|---|
| PrivyLayer | `privylayer` | Reversible PII masking for text |
| PrivyLayer-Images | `privylayer-images` | Irreversible visual PII masking for images |

Both components address different forms of sensitive information exposure in modern AI workflows.

### 🔹 PrivyLayer — Text Privacy

A reversible masking engine that detects sensitive information in text and replaces it with structured privacy tokens.

Original information can be restored after the AI response using a locally maintained context object.

### 🔹 PrivyLayer-Images — Visual Privacy

A computer vision-based privacy extension that detects sensitive visual information and permanently obscures confidential regions using black-box masking.

Unlike text masking, image masking is intentionally irreversible.

---

## 🎯 2. The Problem

Modern AI applications frequently process user-provided information.

Consider an application that sends the following information to an external LLM:

```text
My name is Rahul.

My Aadhaar number is 1234 5678 9012.

My phone number is 9876543210.

My bank IFSC code is ABCD0123456.
```

Without a privacy layer, sensitive information may be transmitted directly to an external AI provider.

Similarly, applications using vision models may upload:

- Aadhaar cards.
- PAN cards.
- Passports.
- Identity documents.
- Other confidential images.

This creates unnecessary exposure of sensitive information.

### The PrivyLayer Approach

Instead of sending raw information directly to an AI provider, PrivyLayer introduces a preprocessing stage.

```text
                 USER INPUT
                     |
                     |
              +--------------+
              |  PRIVYLAYER  |
              |              |
              | PII Detection|
              | Validation   |
              | Masking      |
              +--------------+
                     |
                     |
              SANITIZED DATA
                     |
                     |
              +--------------+
              |   AI MODEL   |
              |    LLM/VLM   |
              +--------------+
                     |
                     |
               AI RESPONSE
                     |
                     |
              +--------------+
              |  PRIVYLAYER  |
              |  RESTORATION |
              +--------------+
                     |
                     |
                USER OUTPUT
```

The AI model receives sanitized information instead of the original sensitive values.

---

# 🧠 3. How PrivyLayer Works

## 3.1 Text-Based Privacy Protection

PrivyLayer uses a reversible tokenization mechanism.

### Step 1 — Original Input

```text
My Aadhaar number is 1234 5678 1234.
My phone number is 9876543210.
```

### Step 2 — Detection and Validation

PrivyLayer analyzes the input and identifies supported PII entities.

It performs applicable validation checks before masking.

### Step 3 — Reversible Masking

Sensitive values are replaced with structured tokens.

```text
My Aadhaar number is ⟦PII_AADHAAR_x1⟧.

My phone number is ⟦PII_PHONE_x2⟧.
```

### Step 4 — AI Processing

The sanitized text is sent to the external AI model.

The AI processes the available context without receiving the original values.

### Step 5 — Restoration

After receiving the AI response, PrivyLayer uses the original context object to restore the corresponding values.

This allows applications to maintain the original information locally.

**Important:** The restoration context must be protected and managed securely by the application.

---

## 3.2 Image-Based Privacy Protection

PrivyLayer-Images provides a separate visual sanitization pipeline.

Its objective is to prevent confidential visual information from being exposed to external Vision-Language Models.

### Workflow

1. **Input:** An image or identity document is received locally.
2. **Detection:** Computer vision models identify supported sensitive documents and confidential regions.
3. **Localization:** Sensitive regions are identified for masking.
4. **Irreversible Masking:** Permanent black-box overlays obscure the detected regions.
5. **Output:** The sanitized image is saved locally and can subsequently be sent to an external AI model.

Unlike the text component, the image component does not maintain a restoration mechanism.

Once the original sensitive pixels are overwritten in the processed output, they cannot be recovered from that output.

---

# ✨ 4. Key Features

| Feature | Description |
|---|---|
| Advanced PII Detection | Identifies supported sensitive entities in text |
| Reversible Masking | Replaces original values with structured tokens |
| Smart Tokenization | Uses `⟦PII_TYPE_ID⟧` token structures |
| Aadhaar Validation | Implements Verhoeff checksum validation |
| Context Preservation | Maintains a mapping for restoration |
| Visual Document Detection | Detects supported sensitive identity documents |
| Irreversible Image Masking | Applies permanent black-box overlays |
| Local Processing | Performs sanitization on the host environment |
| Lightweight Architecture | Designed for integration into existing AI applications |

---

# 📦 5. Installation

PrivyLayer consists of two separately installable Python packages.

Install only the component you need.

## 5.1 Text Privacy Library

Install using pip:

```bash
pip install privylayer
```

Import:

```python
import privylayer
```

## 5.2 Visual Privacy Library

Install using pip:

```bash
pip install privylayer-images
```

Import:

```python
import privyimage as pi
```

An additional installation alias is maintained:

```bash
pip install privylayer-image
```

Both package names are intended to install the official visual privacy library.

---

# 💻 6. Usage

## 6.1 Text Protection — Mask Sensitive Information

```python
import privylayer

text = """
My phone is 9876543210
and Aadhaar is 987654321096
"""

# Detect and mask sensitive information
mask, context, seen = privylayer.mask(text)

print(mask)
```

The function returns:

| Variable | Purpose |
|---|---|
| `mask` | Sanitized text containing privacy tokens |
| `context` | Mapping required for restoration |
| `seen` | Detection metadata |

Example masked output:

```text
My phone is ⟦PII_PHONE_x1⟧
and Aadhaar is ⟦PII_AADHAAR_x2⟧
```

## 6.2 Text Restoration — Recover Original Information

After sending the masked text to an AI model and receiving its response:

```python
from privylayer import restore

# Response received from the AI model
masked_response = "The phone number is ⟦PII_PHONE_x1⟧"

# Restore original information
original = restore(masked_response, context)

print(original)
```

The restoration process replaces recognized tokens with their corresponding original values.

**Note:** Keep the original context available throughout the request lifecycle. Losing it prevents restoration.

---

## 6.3 Image Protection — Mask Sensitive Documents

Import the visual privacy library:

```python
import privyimage as pi

# Original sensitive image
img_file_path = "example_aadhaar.jpg"

# Perform irreversible visual masking
pi.mask_img(img_file_path)
```

Supported image formats:

- JPG
- JPEG
- PNG
- WEBP

The image processing pipeline detects supported identity documents, identifies sensitive regions, and applies black-box overlays.

The resulting sanitized image can be used in external AI workflows.

---

# 🇮🇳 7. Supported Data Types

## Text-Based Detection

The current text implementation focuses on Indian PII formats.

| Data Type | Detection | Additional Validation |
|---|---|---|
| Phone Numbers | Yes | Structural validation |
| Email Addresses | Yes | Pattern validation |
| Aadhaar Numbers | Yes | Verhoeff checksum |
| PAN Numbers | Yes | Structural pattern matching |
| IFSC Codes | Yes | Structural pattern matching |

### Aadhaar Checksum Validation

PrivyLayer implements the Verhoeff algorithm to validate the mathematical checksum of detected Aadhaar numbers.

This helps identify numbers that satisfy or fail the checksum validation.

**Important:** Checksum validity does not establish that an Aadhaar number has been officially issued or belongs to a particular person.

### PAN and IFSC Validation

PAN and IFSC detection currently relies on structural pattern matching.

PrivyLayer does not connect to government databases or banking APIs to establish the existence or authenticity of these records.

## Image-Based Detection

PrivyLayer-Images focuses on sensitive identity documents, including:

- Aadhaar Cards.
- PAN Cards.
- Passports.

The visual detection pipeline identifies supported document structures and masks confidential regions.

---

# 🏗️ 8. Architecture

PrivyLayer follows a modular architecture with two independent processing pipelines.

### Text Processing Pipeline

```text
User Text
    |
    v
PII Detection
    |
    v
Entity Identification
    |
    v
Validation
    |
    v
Token Generation
    |
    v
Masked Text + Context
    |
    v
External LLM
    |
    v
AI Response
    |
    v
Token Restoration
    |
    v
Final Response
```

### Image Processing Pipeline

```text
Sensitive Image
      |
      v
Image Preprocessing
      |
      v
Document Detection
      |
      v
Sensitive Region Identification
      |
      v
Black-Box Masking
      |
      v
Sanitized Image
      |
      v
External VLM
```

### Design Principles

- Local-first processing.
- Minimal external dependencies.
- Separation of detection and masking.
- Reversible text protection.
- Irreversible visual sanitization.
- Integration-friendly Python interfaces.

---

# ⚡ 9. Performance

PrivyLayer is designed to introduce minimal overhead into AI processing workflows.

## Text Library

The text library uses optimized detection and masking operations.

Actual processing time depends on:

- Input size.
- Number of detected entities.
- Validation operations.
- Hardware configuration.
- Application environment.

## Image Library

The following are the recorded image-processing benchmarks:

| Hardware | Processing Latency |
|---|---|
| NVIDIA T4 GPU | 2.5–4 seconds |
| Higher-tier GPUs | Less than 2 seconds |

Image processing is designed to use dedicated GPU acceleration for computer vision workloads.

**Benchmark note:** These are recorded reference figures, not universal performance guarantees. Actual performance depends on image dimensions, models, hardware, and execution environment.

---

# 🛡️ 10. Security and Privacy Considerations

PrivyLayer follows a local-first privacy approach.

### No External Transmission During Sanitization

The sanitization process is designed to run on the user's host environment without requiring external network calls for the core masking operations.

### Reversible Text Protection

The original sensitive information is maintained in a context mapping so it can be restored when necessary.

Applications should:

- Protect context objects.
- Avoid logging original sensitive information.
- Avoid exposing context to external AI providers.
- Limit context lifetime.
- Use secure storage when persistence is necessary.

### Irreversible Visual Protection

PrivyLayer-Images applies permanent black-box overlays to detected confidential regions.

The original image should be preserved separately only when required and stored securely.

### Important Security Boundary

PrivyLayer is a privacy preprocessing layer, not a complete security or compliance solution.

Its effectiveness depends on detection accuracy, correct integration, secure context management, and verification of the sanitized output.

Developers should not assume that every possible sensitive value or image region will always be detected.

---

# ⚠️ 11. Limitations

Transparency is important for security-related software.

The following limitations should be considered when integrating PrivyLayer.

### 1. No Official PAN/IFSC Verification

PAN and IFSC detection relies on structural pattern matching.

The library does not verify identity ownership, bank account existence, or official registration.

### 2. Aadhaar Checksum Only

Verhoeff checksum validation verifies mathematical integrity.

It does not perform biometric verification, OTP authentication, or government database verification.

### 3. Pattern-Based Detection

The text detection engine relies on patterns and validation logic.

It may produce false positives or miss information written in unexpected formats.

### 4. Context Dependency

Text restoration requires the original context object.

If the context is lost, corrupted, or unavailable, the original information cannot be restored through the library.

### 5. No Global Storage

PrivyLayer does not maintain a global restoration database.

Applications are responsible for securely managing context objects.

### 6. Visual Detection Limitations

Image masking depends on successful document and region detection.

Low-resolution, rotated, damaged, partially visible, or unusual documents may affect detection accuracy.

Developers should review sanitized images before transmitting them to external AI systems.

### 7. Hardware Requirements

PrivyLayer-Images is optimized for dedicated GPU environments.

The recommended minimum hardware configuration is an NVIDIA T4 GPU or equivalent, according to the current project requirements.

---

# 🗺️ 12. Roadmap

PrivyLayer is continuously evolving.

Planned improvements include:

- [ ] AI-based entity and personal-name detection.
- [ ] Risk-scoring system for data sensitivity.
- [ ] International PII detection support.
- [ ] Country-specific detection and validation modules.
- [ ] Expanded visual document detection.
- [ ] API Gateway integration.
- [ ] Improved detection accuracy.
- [ ] Additional AI framework integrations.
- [ ] Performance optimizations.

Contributions and suggestions are welcome.

---

# 🤝 13. Contributing

PrivyLayer is an open-source project, and contributions from the developer community are welcome.

You can contribute by:

- Reporting bugs.
- Suggesting new features.
- Improving detection patterns.
- Adding country-specific PII support.
- Improving documentation.
- Optimizing performance.
- Submitting pull requests.

### Contribution Workflow

1. Fork the repository.
2. Clone your fork.
3. Create a new feature branch.
4. Implement your changes.
5. Add or update tests.
6. Run the test suite.
7. Submit a pull request.

Example:

```bash
git clone https://github.com/NithishProgrammer/PrivyLayer.git

cd PrivyLayer

git checkout -b feature/new-detection
```

Please ensure that contributions do not introduce unnecessary external data transmission or compromise the privacy-first architecture.

---

# 📄 14. License

PrivyLayer is released under the **MIT License**.

You are free to use, modify, distribute, and integrate the software in accordance with the license terms.

---

# 👨‍💻 15. About the Developer

**Built by Nithish 🚀**

PrivyLayer is developed by Nithish, a student developer interested in Python, Artificial Intelligence, privacy engineering, and building practical developer tools.

The project explores an important challenge in modern AI development:

**How can we use powerful external AI models without unnecessarily exposing the sensitive information of the people using them?**

PrivyLayer is an attempt to address this challenge through lightweight, developer-friendly privacy infrastructure.

- **Developer Portfolio:** https://nithishprogrammer.github.io/Nithish/
- **PrivyLayer Website:** https://nithish.qzz.io/

---

# 🌍 16. Vision

### Making AI Safer by Protecting Sensitive Information at the Source.

AI should be accessible without requiring people to sacrifice their privacy.

PrivyLayer aims to make privacy protection a natural part of AI application development.

Whether it is a simple chatbot, an enterprise AI application, or a vision-powered intelligent system, sensitive information should be protected before it reaches external AI infrastructure.

**Privacy shouldn't be an afterthought. It should be part of the AI pipeline.**

---

⭐ If you find PrivyLayer useful, consider giving the project a star on GitHub!

**Built with ❤️ by Nithish.**
