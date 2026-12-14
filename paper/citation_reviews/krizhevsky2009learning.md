# krizhevsky2009learning — KEEP

Existence confirmed. The [official CIFAR page](https://cave.cs.toronto.edu/kriz/cifar.html) identifies Alex Krizhevsky’s *Learning Multiple Layers of Features from Tiny Images* (2009), links it, and instructs dataset users to cite it. The [author homepage](https://cave.cs.toronto.edu/kriz/index.html) independently lists the same work under MSc thesis.

Metadata match: sole author Alex Krizhevsky; exact title and year as entered. University of Toronto is corroborated by the author’s [2012 ImageNet paper, reference 12](https://cave.cs.toronto.edu/kriz/imagenet_classification_with_deep_convolutional.pdf#page=9). The dataset page calls the work a technical report, so the existing `@techreport` form is defensible despite the thesis description on the author homepage. No mandatory metadata correction found.

| Actual use | Verdict | Evidence |
| --- | --- | --- |
| `paper/sections/3_protocol.tex:5` — CIFAR-10 has 32×32 RGB images and ten classes | SUPPORTS | Official dataset description gives dimensions/classes; the layout section specifies RGB channels. Its requested citation is this report. Actual experimental use remains an author-reported procedure. |
| `paper/sections/A_appendix.tex:14` — CIFAR-10 is available at its official dataset page | SUPPORTS | The linked official page supplies dataset download links and requests the report citation. |

Required fixes: none. No manuscript or bibliography files changed.

Limitations: the [2009 PDF](https://www.cs.toronto.edu/~kriz/learning-features-2009-TR.pdf) was inaccessible through browsing at both its original and redirected official URLs; a local download failed DNS resolution. Full report text was not inspected. The complete official dataset page and author homepage were available, so this is not an abstract-only assessment. Download archives and local data provenance were not audited; scope was limited to the two cited sentences. No other citation reviews were consulted.

Provenance: requested_model `gpt-6-astra`; requested_effort `xhigh`; runtime_model `null`; runtime_effort `null`; review_independence `unknown`; acceptance_status `provisional`; review_completed `true`.
