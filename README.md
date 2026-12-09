<p><a id="top"></a></p>
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
    <img alt="Lucas Fang — Hardware–Software Co-Design, with interests in MLOps, RTL, IC, ASIC/FPGA, power electronics, and ML and cryptography research." src="./assets/hero-light.svg" width="100%" />
  </picture>
</p>

<h1 align="center">Lucas Fang (Qingyang Fang)</h1>
<p align="center">
  <b>Hardware–Software Co-Design</b>
</p>
<p align="center">
  <img src="https://komarev.com/ghpvc/?username=lucialuka&amp;label=Profile%20views&amp;color=0066CC&amp;style=flat" alt="GitHub profile views counter" />
</p>
<p align="center">
  <a href="https://lucialuka.github.io/">Website</a> &nbsp;·&nbsp;
  <a href="https://lucialuka.github.io/projects/">Projects</a> &nbsp;·&nbsp;
  <a href="https://lucialuka.github.io/blog/technical/">Technical Blog</a> &nbsp;·&nbsp;
  <a href="https://lucialuka.github.io/blog/insights/">Insights</a> &nbsp;·&nbsp;
  <a href="https://lucialuka.github.io/connect/">Connect</a>
</p>

<hr/>

<p>
  I’m an electrical and computer engineering student who enjoys building across the software stack, from full-stack applications and AI infrastructure to low-level systems and hardware. I’m interested in MLOps, RTL, IC, ASIC/FPGA, and power electronics. I’ve also worked on ML and cryptography research.
</p>
<p>
  <strong>Focus:</strong> Hardware–software co-design · MLOps · RTL · IC · ASIC/FPGA · Power electronics.
</p>

<h2>Areas I Explore</h2>
<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/interests-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/interests-light.svg" />
    <img alt="Apple-fluid overview of interests spanning MLOps, RTL and IC design, ASIC and FPGA, power electronics, and ML and cryptography research." src="./assets/interests-light.svg" width="100%" />
  </picture>
</p>

<p><a id="openassembler"></a></p>
<h2>Featured Build — OpenAssembler (v0.4.0)</h2>
<p>
  <a href="https://github.com/lucialuka/OpenAssembler">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/openassembler-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="./assets/openassembler-light.svg" />
      <img alt="OpenAssembler v0.4.0 summary: 1.3-5.0x vs TorchInductor in 19/20 passing A100 runs, 52 us CUDA-graph forward enqueue, and 5,461 passing tests." src="./assets/openassembler-light.svg" width="100%" />
    </picture>
  </a>
</p>
<p>
  <strong>OpenAssembler</strong> compiles PyTorch repositories, typed <code>@kernel</code> Python functions, CUDA C/C++ (with automatic PyTorch extension <code>.cu</code> host-block isolation), and PTX directly into native <strong>NVIDIA Ampere (<code>sm_80</code>) SASS</strong> and executable cubins. Production runs load OpenAssembler-owned cubins via the CUDA driver with zero Triton, TorchInductor, <code>ptxas</code>, or cuBLAS fallback.
</p>
<ul>
  <li><strong>Whole-model A100 parity (Dec 2):</strong> faster than TorchInductor in <strong>19 of 20 passing train/inference benchmarks (1.32–4.99×)</strong>; <code>causal_decoder</code> standard inference runs at <code>0.95×</code> (bound by FP32 LM-head GEMM throughput).</li>
  <li><strong>Runtime &amp; compiler engineering:</strong> shape-general kernels replace per-shape admission, a register-allocator fix reduced large matrix usage from 192 → 128 registers, on-device index checks removed host sync stalls, and per-phase CUDA graphs with a guarded forward fast path cut <code>causal_decoder-small</code> host enqueue from <strong>429 µs → 52 µs</strong>.</li>
  <li><strong>Single-kernel boundaries:</strong> 42 exact FP16/BF16 GEMM contracts install 34 tuned policies and 8 baseline retentions (1.033–2.460× over OA baseline), while same-source <code>ptxas</code> and cuBLAS remain faster on isolated GEMM shapes.</li>
  <li><strong>Install via Homebrew:</strong> <code>brew tap lucialuka/openassembler https://github.com/lucialuka/OpenAssembler &amp;&amp; brew install lucialuka/openassembler/openassembler</code></li>
</ul>
<p>
  <a href="https://github.com/lucialuka/OpenAssembler">Repository ↗</a> &nbsp;·&nbsp;
  <a href="https://github.com/lucialuka/OpenAssembler/releases/tag/v0.4">v0.4.0 Release ↗</a> &nbsp;·&nbsp;
  <a href="https://github.com/lucialuka/OpenAssembler/blob/main/docs/ARCHITECTURE.md">Architecture ↗</a> &nbsp;·&nbsp;
  <a href="https://github.com/lucialuka/OpenAssembler/blob/main/docs/SM80_NOTES.md">SM80 Notes ↗</a> &nbsp;·&nbsp;
  <a href="https://github.com/lucialuka/OpenAssembler/blob/main/docs/STATUS.md">Status ↗</a> &nbsp;·&nbsp;
  <a href="https://lucialuka.github.io/blog/technical/openassembler-architecture.html">Technical Blog ↗</a>
</p>

<details>
<summary><b>OpenAssembler deep dive — architecture, SM80 reverse-engineering, and A100 table</b></summary>

<table>
  <thead>
    <tr>
      <th>Area</th>
      <th>Verified State (Dec 2026)</th>
      <th>Boundary</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Whole-model parity</strong></td>
      <td>19 / 20 A100 cases 1.32–4.99× vs. TorchInductor</td>
      <td><code>causal_decoder-standard</code> inference is 0.95×; <code>EmbeddingBag</code> merged after benchmark run</td>
    </tr>
    <tr>
      <td><strong>Model &amp; kernel inputs</strong></td>
      <td>Zero-TOML PyTorch repos (GQA, MHA, Philox dropout, grouped Conv, AdamW/LR, custom ops), <code>@kernel</code> Python, <code>.cu</code> auto-isolation, PTX</td>
      <td>Bounded to SM80/A100 contracts; unsupported ops fail explicitly</td>
    </tr>
    <tr>
      <td><strong>SM80 ISA reverse-engineering</strong></td>
      <td>541 PTX forms, 13,816 observed instructions, 88 opcode families, 137-seed bit-flip fuzzing, <code>BSSY/BSYNC</code> divergent loop reconvergence</td>
      <td>Donor <code>ptxas</code> cubin supplies ELF container; OA owns and checks all executable <code>.text</code></td>
    </tr>
    <tr>
      <td><strong>Repository test suite</strong></td>
      <td>5,461 passed (Dec 3 local run)</td>
      <td>143 optional skips; CUDA-graph replay matched direct launches bit-for-bit</td>
    </tr>
  </tbody>
</table>

</details>

<h3>Also Built — Grand Tool (<a href="https://github.com/lucialuka/UI-Automation">UI-Automation</a>)</h3>
<p>
  An MCP-first local Python design workflow connecting prompts and reference context → DeepSeek UI blueprint → Pencil MCP design exports → human review checkpoint → runnable HTML or React/Tailwind demos. <a href="https://lucialuka.github.io/projects/#grandtool">Overview on website ↗</a>
</p>

<p><a id="experience"></a></p>
<h2>Experience, Research &amp; Recognition</h2>
<ul>
  <li><strong>Machine Learning Intern · University of California, Santa Cruz (Inter-Networking Research Group) · Jun–Aug 2026</strong><br/>
  Analyzed asynchronous peer-to-peer soft-clustered gossip knowledge distillation convergence toward an <code>O(1/ηT)</code> rate; integrated network simulations and IID data engineering to reduce noise to a ~5% neighborhood of the theoretical convergence rate (40–61× disagreement reduction across heterogeneous peers).</li>
  <li><strong>Education:</strong> Hangzhou Foreign Languages School — Computational and Applied Mathematics (2024–2027).</li>
  <li><strong>Honors:</strong> Berkeley Math Tournament (National Individual 1st Place) · Stanford Math Tournament (Global 3rd Place) · International Mathematical Modeling Challenge (Finalist) · AMC &amp; AIME.</li>
</ul>

<table>
  <thead>
    <tr>
      <th>Selected Publications &amp; Preprints</th>
      <th>Venue / Identifier</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><em>Turning Experience into Better Decisions: Test-Time Evolution for LLM Agents</em></td>
      <td><a href="https://openreview.net/forum?id=FAZM1G8JJZ&referrer=%5Bthe%20profile%20of%20Lucas%20Qingyang%20Fang%5D(%2Fprofile%3Fid%3D~Lucas_Qingyang_Fang1)">NeurIPS 2026 Workshop (PALM) ↗</a></td>
    </tr>
    <tr>
      <td><em>Convergence Theory of Knowledge Distillation in Asynchronous P2P Gossip Learning Network</em></td>
      <td><a href="https://arxiv.org/abs/2609.01952">arXiv:2609.01952 ↗</a></td>
    </tr>
    <tr>
      <td><em>Predictive Memory Localization: Forecasting Selective Intervention Paths from Internal Signals</em></td>
      <td><a href="https://arxiv.org/pdf/2608.12892">arXiv:2608.12892 ↗</a></td>
    </tr>
    <tr>
      <td><em>Data Leakages in Lattice Based Cryptography System from Discrete Gaussian Distribution</em></td>
      <td><a href="https://scholar.google.com/citations?user=5snMbcMAAAAJ&amp;hl=en">Cryptography Research ↗</a></td>
    </tr>
  </tbody>
</table>

<p><a id="connect"></a></p>
<h2>Connect</h2>
<p>
  Open to hardware–software co-design and full-stack software engineering.<br/>
  <strong><a href="https://www.linkedin.com/in/qingyang-f-0320563a3/">LinkedIn (Qingyang-Lucas-Fang) ↗</a></strong> &nbsp;·&nbsp;
  <strong><a href="https://github.com/lucialuka">GitHub (lucialuka) ↗</a></strong> &nbsp;·&nbsp;
  <strong><a href="mailto:LucasFang2@outlook.com">Email (LucasFang2@outlook.com) ↗</a></strong> &nbsp;·&nbsp;
  <strong><a href="https://lucialuka.github.io/">Website ↗</a></strong> &nbsp;·&nbsp;
  <strong><a href="https://scholar.google.com/citations?user=5snMbcMAAAAJ&amp;hl=en">Google Scholar ↗</a></strong>
</p>
<p align="right"><a href="#top">Back to top ↑</a></p>
