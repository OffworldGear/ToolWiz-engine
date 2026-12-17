# Fusion MCP servers and CAM API (MCP-, API-)

## MCP servers

### MCP-01 Three Autodesk MCP servers exist
- **Fusion MCP Server (desktop):** turns a running Fusion desktop session into an MCP endpoint for real-time modeling, command execution and inspecting the active document. Local only, no authentication, desktop app only (not the web client). Enabled under **Preferences > General > API**; client must speak Streamable HTTP (Claude Desktop, Cursor, VS Code named). `[SRC-63 DOC] [SRC-64 DOC]`
- **Fusion Data MCP Server (cloud):** access to Manufacturing Data Model data (hubs, projects, folders, items) via developer.api.autodesk.com with OAuth. `[SRC-63 DOC]`
- **Fusion Compute MCP (cloud, public beta):** runs Fusion sessions in the cloud through the TypeScript API (7,000+ endpoints planned), including setups, CAM templates, toolpaths (adaptive roughing, parallel finishing shown) and posted NC code. Endpoint `https://developer.api.autodesk.com/da/v3/mcp/fusion`; needs Autodesk account, Fusion license, Fusion Team hub. Beta limits: 2 concurrent sessions, 1 h max, 15 min idle stop, sessions are temporary (save to Fusion Team or export). Simulation not mentioned. `[SRC-65 BLOG] [SRC-79 BLOG]`

### MCP-02 The desktop MCP tool list is not documented
Autodesk says tools are discovered at connection time and may change between releases. A rules system must not hard-code MCP tool names; read the tool list at connect time. `[SRC-63 DOC] [SRC-64 DOC]`

### MCP-03 MCP builds on the Fusion API
Autodesk describes Fusion MCP as building on the existing API, scripting and automation ecosystem rather than replacing it. In practice, CAM control goes through the CAM API objects below. `[SRC-66 BLOG]`

### MCP-04 MCP changes in 2026
- 17 Jul 2026: bulk property editing of components via natural language in the Fusion MCP Server. `[SRC-52 DOC]`
- Nov 2026: MCP preferences reachable from the application menu. `[SRC-78 BLOG]`
- Apr 2026: writing and running Fusion API scripts from Autodesk Assistant. `[SRC-52 DOC]`
- 11 Dec 2026 (overview post, no new build): the desktop server is enabled under Preferences > General > API and needs
  Fusion running; Fusion shows the local endpoint once enabled; the tool list is dynamic per release. Claude Desktop
  needs a small local proxy because it does not take direct local HTTP servers (Claude Code connects over HTTP, as in
  `cam_rules/MCP_SETUP.md`). Compute MCP (still public beta) needs Autodesk OAuth, an active Fusion licence and a Fusion
  Team hub, and "can work with CAM setups, machining templates, toolpaths, and posted NC code"; beta sessions are
  temporary, so work must be saved to Fusion Team or exported before the session ends. `[SRC-81 BLOG]`

## CAM API

### API-01 Getting the CAM product
`cam = adsk.cam.CAM.cast(doc.products.itemByProductType('CAMProductType'))`. The CAM product exists only if the Manufacture workspace has been used in the document. Navigate `cam.setups` → `setup.operations` / `setup.folders` / `setup.allOperations`; `cam.documentToolLibrary` holds document tools. `[SRC-60 DOC]`

### API-02 Creating setups
`setups.createInput(adsk.cam.OperationTypes.MillingOperation)`, set `models`, set parameters, `setups.add(input)`. Stock example: `stockMode = SetupStockModes.RelativeBoxStock`, `job_stockOffsetMode='simple'`, `job_stockOffsetSides`, `job_stockOffsetTop`, `wcs_origin_boxPoint='top 1'`; read size back from `job_stockInfoDimensionX/Y`. Other names: `wcs_origin_mode`, `job_programComment`, `job_programName`. Also `Setup.createFromCAMTemplate2`. `[SRC-60 DOC] [SRC-62 DOC]`

### API-03 Creating operations by strategy name
`setup.operations.createInput('<strategy>')`, set `.tool`, set geometry via the `model` parameter, then `operations.add(input)`. Valid strategy names come from `Operations.compatibleStrategies`; availability depends on licence/extension and is reported by `isGenerationAllowed` (e.g. `steep_and_shallow` needs the extension). Names seen in samples: `face`, `adaptive`, `parallel`, `scallop`, `steep_and_shallow`. `[SRC-60 DOC] [SRC-62 DOC]`

### API-04 Parameters are accessed by name
`op.parameters.itemByName('stepover')`. Set either `.expression` (string as typed in the UI, evaluated in document CAM units, may reference other parameters, e.g. `tool_diameter*0.1`) or `.value` (internal units; replaces any expression). To find a name: **Shift + hover** over a dialog field, or the CAM_API_Utilities add-in's Export Parameters command. Parameters behind an unchecked enabling checkbox exist but are not editable; tool-owned values like `tool_diameter` are read-only in the operation but usable in expressions. `[SRC-61 DOC]`

### API-05 Parameter value types
`BooleanParameterValue` (e.g. `bothWays`), `IntegerParameterValue`, `StringParameterValue` (expression needs single quotes), `FloatParameterValue` (e.g. `finishingStepover`), `ChoiceParameterValue` (internal names, e.g. `tool_coolant='flood mist'`), `CadObjectParameterValue` (e.g. `model`), `CadContours2dParameterValue` (`contours`, `stockContours`, `pockets`; via `getCurveSelections()`; Chain, Face Contour, Pocket, Pocket Recognition, Silhouette; **sketch profiles not supported**), `CadMachineAvoidGroupsParameterValue` (`checkSurfaceSelectionSets`). `[SRC-61 DOC]`

### API-06 API internal units (`.value`)
Length **cm**, angle deg, linear velocity **mm/min**, rotational velocity rpm, time s, area cm², volume cm³. A common bug is treating cm as mm (Autodesk's own sample compares tool diameter 1.2-1.4 meaning cm). Prefer `.expression` with explicit units (`'0.1 in'`, `'3 mm'`). `[SRC-61 DOC] [SRC-62 DOC]`

### API-07 Parameter names seen in Autodesk samples
Operations: `tolerance`, `stepover`, `direction`, `passAngle`, `maximumStepdown`, `fineStepdown`, `flatAreaMachining`, `cuspHeightStepover`, `cuspHeightStepdown`, `boundaryMode`, `machiningBoundarySel`, `useAvoidFlats`, `spiral`, `shallowSpiral`, `offsetSmoothing`, `finishingStepover`, `bothWays`. Tool: `tool_type` (`'face mill'`, `'bull nose end mill'`, `'ball end mill'`), `tool_diameter`, `tool_fluteLength`, `tool_spindleSpeed`, `tool_feedCutting`, `tool_coolant`. Presets can be matched by name pattern (`'alu* rou*'`). `[SRC-61 DOC] [SRC-62 DOC]`

### API-08 Tool library queries
Walk `toolLibraries.urlByLocation(LibraryLocations.Fusion360LibraryLocation)` → `toolLibraryAtURL`; or `library.createQuery()` with `criteria.add('tool_type', ...)`, `'tool_diameter.min'`, `'tool_diameter.max'`, `'tool_fluteLength.min'`. `[SRC-62 DOC]`

### API-09 Toolpath generation is asynchronous
`cam.generateToolpath(op | collection | setup)` / `cam.generateAllToolpaths(skipValid)` return a `GenerateToolpathFuture` (`isGenerationCompleted`, `numberOfCompleted`, `numberOfOperations`). Wait for completion and check `operation.hasToolpath` (and warnings/errors) before posting or making setup sheets. `[SRC-60 DOC] [SRC-62 DOC]`

### API-10 Post processing and NC programs
Legacy: `PostProcessInput.create(name, postConfig, folder, units)` + `cam.postProcess(...)`; post properties via `NamedValues`, names must match the post. Current: `ncPrograms.createInput()` with `nc_program_filename`, `nc_program_output_folder`, `nc_program_openInEditor`; post params like `builtin_tolerance`, `builtin_minimumChordLength` via `updatePostParameters`; `newProgram.postProcess(NCProgramPostProcessOptions.create())`. Find posts with `postLibrary.createQuery` (vendor, capability). Nov 2026: NC Program attributes set via API are passed to posts as JSON `ncprogram-attributes`. Setup sheets: `cam.generateAllSetupSheets(SetupSheetFormats.HTMLFormat, ...)`. `[SRC-60 DOC] [SRC-62 DOC] [SRC-52 DOC]`

### API-11 Recent API additions relevant to CAM
Mar 2026: selecting reference tools for operations that use them (rest machining). May 2026: UCS support. Sep 2026: TypeScript API fully released (Compute MCP uses it). `[SRC-52 DOC]`

November 2026 release (shipped with v.2707.1.23; captured 2026-12-17): `[SRC-67 DOC]`
- **Retired** (still callable for now): `RecognizedHole.recognizeHoles` and `RecognizedHoleGroup.recognizeHoleGroups`;
  use `RecognizedHole.recognizeHolesWithInput` and `RecognizedHoleGroup.recognizeHoleGroupsWithInput`.
  `RecognizedHolesInput.filterPartialHoles` is retired; use `RecognizedHolesInput.arePartialHolesFiltered`.
- Hole/pocket recognition reports blends, chamfers and fillets: `RecognizedBlend(s)`, `RecognizedChamfer`,
  `RecognizedFillet`, `RecognizedPocket.topBlends` / `bottomBlends`.
- `ToolPreset.supportedStockMaterials` gets/sets the stock materials a preset is associated with.
- `CAM.activeContainer` (returns null when nothing is active).
- `MultiAxisMachineElement.toolOrientationRotationPreference`: whether rotation of the tool orientation about the
  spindle axis is used or ignored (machine definitions, relevant to the T-200A 4-axis setup).
- `CAMTemplate.createFromOperationBases`: create a CAM template from a list of operations.
- Tool assembly geometry: `AssemblyComponentGeometryInput`, `AssemblyComponentGeometry.loadGeometryInto` / `setGeometry`.
- Additive setup/FEA APIs no longer preview.
