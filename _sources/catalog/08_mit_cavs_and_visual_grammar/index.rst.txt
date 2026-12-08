:layout: book
:type: catalog_entry
:order: 8
:title: MIT CAVS (1967) and Gestalt Visual Grammar in GEOMETOR SVG Architecture
:breadcrumb_title: VIII. MIT CAVS & Visual Grammar
:excerpt: Institutional lineage of György Kepes's MIT Center for Advanced Visual Studies (1967), verified archival links, and an explicit mapping from Gestalt visual-grammar principles to GEOMETOR's 5-layer --geom-* SVG architecture.

.. _kepes-08:

==========================================================================
MIT CAVS (1967) and Gestalt Visual Grammar in GEOMETOR SVG Architecture
==========================================================================

.. enunciation::

   In 1967, György Kepes founded the MIT Center for Advanced Visual Studies (CAVS) to
   translate the visual-grammar research of *Language of Vision* (1944) and *Vision +
   Value* (1965–1966) into collaborative art–science practice. Every core principle of
   Kepes's plastic organization—figure-ground separation, hierarchical focal emphasis,
   structural clarity, and semantic visual coding—maps directly onto GEOMETOR's canonical
   five-layer ``.euclid-graphic`` SVG architecture and ``--geom-*`` design tokens.

Catalog Provenance
------------------

.. list-table::
   :widths: 26 74

   * - **Catalog ID**
     - ``KEPES-08``
   * - **Institutional Lineage**
     - MIT Center for Advanced Visual Studies (1967) · :ref:`person-kepes` · :ref:`person-piene` · :ref:`cite-blakinger-2016`
   * - **Verified Archival Holdings**
     - :ref:`source-mit-cavs-archives` (`MC-0773`, `AC-0664`, `act.mit.edu/cavs`) · :ref:`source-smithsonian-aaa-kepes` (AAA 725, Stanford `M1796`, Eger)
   * - **GEOMETOR Concordance**
     - `geometor/explorer <https://geometor.github.io/explorer/>`_, `geometor/byrne <https://geometor.github.io/byrne/>`_, `geometor/model <https://geometor.github.io/model/>`_

MIT Center for Advanced Visual Studies (CAVS, 1967)
---------------------------------------------------

After two decades teaching visual design at MIT's School of Architecture and Planning and
editing the *Vision + Value* series (:ref:`kepes-07`), :ref:`person-kepes` established
the :term:`MIT CAVS` in 1967. Conceived as a fellowship workshop where visual artists
collaborated directly alongside MIT physicists, engineers, and materials scientists,
CAVS pioneered civic-scale light art, kinetic optical environments, laser projections,
holography, and ecological media.

Among the inaugural fellows was German Group ZERO co-founder :ref:`person-piene`, who
succeeded Kepes as CAVS director in 1974 and stewarded the center's evolution into MIT's
modern Program in Art, Culture and Technology (`MIT ACT / CAVS <https://act.mit.edu/cavs>`_).
As documented in John R. Blakinger's archival study in *Tate Papers* No. 25
(:ref:`cite-blakinger-2016`), CAVS institutionalized Kepes's lifelong thesis that visual
communication requires systematic structural rigor rather than isolated stylistic ornament.

Mapping Kepes's Visual Grammar to GEOMETOR's 5-Layer ``--geom-*`` SVG Standard
------------------------------------------------------------------------------

Just as Oliver Byrne's chromatic *Elements* (`geometor/byrne <https://geometor.github.io/byrne/>`_)
anticipated *Sign, Image, Symbol* (:ref:`cite-kepes-1966-sign`) by replacing verbose
letter labels with semantic color coding, GEOMETOR's canonical vector graphics standard
(`geometor/explorer <https://geometor.github.io/explorer/>`_) operationalizes Kepes's
Gestalt visual-grammar principles as a deterministic five-layer SVG paint order with
theme-adaptive CSS custom properties:

.. list-table::
   :header-rows: 1
   :widths: 22 22 26 30

   * - Kepes Visual-Grammar Principle
     - GEOMETOR SVG Layer
     - Semantic ``--geom-*`` Tokens
     - Role in Exact Mathematical Diagrams
   * - **Spatial Field & Ground Plane** (Figure–ground enclosure)
     - ``data-layer="graphics"``
     - ``--geom-canvas-bg``, ``--geom-panel-stroke``, ``--geom-assert-bg``
     - Establishes the calm receptive ground, modular frame, and translucent filled regions without competing against active lines.
   * - **Dynamic Tension & Focal Vector** (Optical emphasis)
     - ``data-layer="highlights"``
     - ``--geom-accent``, ``--geom-accent-bg``
     - Elevates the decisive geometric invariant—equilibrium lever, CSL fundamental square, or nodal diagonal—into immediate perceptual priority.
   * - **Linear Structure & Continuity** (Gestalt grouping)
     - ``data-layer="elements"``
     - ``--geom-assert``, ``--geom-coincide``, ``--geom-grid``, ``--geom-axis``
     - Encodes distinct mathematical families (base lattice vs. rotated lattice, odd vs. even growth parity, symmetric vs. anti-symmetric modes) cleanly.
   * - **Focal Anchors & Coincidence** (Point articulation)
     - ``data-layer="points"``
     - ``--geom-point-stroke``, ``--geom-accent``, ``--geom-fg``
     - Isolates exact symbolic intersections, visual centroids, and universal rational crossings with high-contrast halo separation.
   * - **Symbolic Signification** (*Sign, Image, Symbol*)
     - ``data-layer="labels"``
     - ``--geom-fg``, ``--geom-muted``, ``--geom-font-mono``
     - Places concise algebraic signifiers above all geometry with guaranteed legibility across both dark-mode and light-mode reading environments.

Verified Institutional Archives and Research Portals
----------------------------------------------------

Researchers seeking primary archival manuscripts, photographs, correspondence, or
exhibition documentation of György Kepes's work should consult the following verified
institutional collections directly:

1. **Smithsonian Archives of American Art** — *György Kepes Papers, 1919–2002* (Finding Aid 725):
   `https://www.aaa.si.edu/collections/gyorgy-kepes-papers-725 <https://www.aaa.si.edu/collections/gyorgy-kepes-papers-725>`_ (:ref:`cite-aaa-kepes-papers`)
2. **MIT Libraries, Distinctive Collections** — *György Kepes Papers* (``MC-0773``):
   `https://archivesspace.mit.edu/repositories/2/resources/1345 <https://archivesspace.mit.edu/repositories/2/resources/1345>`_ (:ref:`cite-mit-mc0773`)
3. **MIT Libraries, Distinctive Collections** — *MIT Center for Advanced Visual Studies Records* (``AC-0664``):
   `https://archivesspace.mit.edu/repositories/2/resources/1357 <https://archivesspace.mit.edu/repositories/2/resources/1357>`_ (:ref:`cite-mit-ac0664`)
4. **MIT Program in Art, Culture and Technology (ACT / CAVS Archive)**:
   `https://act.mit.edu/cavs <https://act.mit.edu/cavs>`_
5. **Stanford University Special Collections** — *György Kepes Papers* (``M1796``):
   `https://oac.cdlib.org/findaid/ark:/13030/c80r9v19 <https://oac.cdlib.org/findaid/ark:/13030/c80r9v19>`_ (:ref:`cite-stanford-m1796`)
6. **Kepes Visual Centre (*Kepes Intézet*), Eger, Hungary**:
   `http://www.kepeskozpont.hu/ <http://www.kepeskozpont.hu/>`_ (:ref:`cite-eger-kepes-centre`)
7. **John R. Blakinger**, *The Aesthetics of Collaboration: Complicity and Conversion at MIT's Center for Advanced Visual Studies*, *Tate Papers* No. 25 (2016):
   `https://www.tate.org.uk/research/publications/tate-papers/25/aesthetics-of-collaboration <https://www.tate.org.uk/research/publications/tate-papers/25/aesthetics-of-collaboration>`_ (:ref:`cite-blakinger-2016`)
