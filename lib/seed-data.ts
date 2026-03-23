export interface Decision {
  id: string;
  source_number: number;
  title: string;
  type: "decision" | "anti-decision";
  authority: string;
  constraint_phrase: string;
  quote: string;
  subsystem: string;
  constraint_class: string;
  constraint_test: string;
  date: string;
  repo_id: string;
}

export const SEED_DECISIONS: Decision[] = [
  {
    id: "OpenRA/OpenRA:pr:22191",
    source_number: 22191,
    title: "Revert \"In RemoveCellsFromPlayerShroud, don't call RemoveSource unless required.\"",
    type: "anti-decision",
    authority: "PunkPun",
    constraint_phrase: "relationship state management",
    quote: "This can cause a crash if the shroud is not removed.",
    subsystem: "Simulation",
    constraint_class: "State Validity / Lifecycle Integrity",
    constraint_test:
      "Reversing this would invalidate the logic that handles player state transitions, particularly when a player becomes a spectator, leading to crashes due to unhandled shroud removal.",
    date: "2025-11-24",
    repo_id: "OpenRA/OpenRA",
  },
  {
    id: "godotengine/godot:pr:107096",
    source_number: 107096,
    title: "Wayland: Implement the xdg-toplevel-icon-v1 protocol",
    type: "decision",
    authority: "ArchercatNEO",
    constraint_phrase: "requires compositor support",
    quote: "Requires a compositor which supports it.",
    subsystem: "UI",
    constraint_class: "Tooling ↔ Runtime Invariants",
    constraint_test:
      "Reversing this would invalidate the assumptions made in the icon management logic that relies on the presence of a compositor supporting this protocol.",
    date: "2025-09-22",
    repo_id: "godotengine/godot",
  },
  {
    id: "godotengine/godot:pr:106837",
    source_number: 106837,
    title: "Add unique Node IDs to support base and instantiated scene refactorings",
    type: "decision",
    authority: "reduz",
    constraint_phrase: "unique node identification",
    quote: "This PR is only to not lose track of the node when renamed in the parent scene.",
    subsystem: "Engine",
    constraint_class: "State Validity / Lifecycle Integrity",
    constraint_test:
      "Reversing this would break the integrity of scene inheritance, leading to potential loss of references and state corruption when nodes are renamed or moved.",
    date: "2025-10-06",
    repo_id: "godotengine/godot",
  },
  {
    id: "godotengine/godot:pr:109812",
    source_number: 109812,
    title: "Edit groups on multiple nodes",
    type: "anti-decision",
    authority: "Roboticy3",
    constraint_phrase: "group management consistency",
    quote:
      "When adding a selection to a group, all selected nodes are added. When removing a selection from a group, all selected nodes that were previously in the group are now removed.",
    subsystem: "UI",
    constraint_class: "State Validity / Lifecycle Integrity",
    constraint_test:
      "Reversing this would invalidate the logic that assumes all selected nodes are correctly added or removed from groups, potentially leading to state corruption.",
    date: "2025-11-20",
    repo_id: "godotengine/godot",
  },
  {
    id: "godotengine/godot:pr:109645",
    source_number: 109645,
    title: "Add support for SDL3 joystick input driver for Android, iOS, visionOS and Web",
    type: "anti-decision",
    authority: "Nintorch",
    constraint_phrase: "joystick input integration",
    quote:
      "I decided it's not really worth it to integrate SDL's Android and web joystick drivers since that wouldn't fix a lot of issues and it might introduce regressions.",
    subsystem: "IO",
    constraint_class: "Tooling ↔ Runtime Invariants",
    constraint_test:
      "Reversing this would invalidate the joystick input handling logic that assumes SDL integration across Android, iOS, visionOS, and Web.",
    date: "2025-12-26",
    repo_id: "godotengine/godot",
  },
  {
    id: "godotengine/godot:pr:112640",
    source_number: 112640,
    title: "Fix crashes on Adreno 5XX GPUs when scenes become occluded",
    type: "anti-decision",
    authority: "m4gr3d",
    constraint_phrase: "EGL context preservation",
    quote:
      "Disable EGL context preservation for Adreno 5XX GPUs to force full context recreation, preventing shader object corruption.",
    subsystem: "Rendering",
    constraint_class: "Tooling ↔ Runtime Invariants",
    constraint_test:
      "Reversing this would invalidate the shader lifecycle management logic, leading to potential shader object corruption and application crashes on Adreno 5XX GPUs.",
    date: "2026-01-06",
    repo_id: "godotengine/godot",
  },
  {
    id: "luanti-org/luanti:pr:6982",
    source_number: 6982,
    title: "Make settings files per-world.",
    type: "anti-decision",
    authority: "red-001",
    constraint_phrase: "per-world settings",
    quote:
      "most of the C++ changes are either there to make sure that settings that should be global (e.g. keymappings) stay that way or to avoid having other code directly read or write to world.mt.",
    subsystem: "IO",
    constraint_class: "Coordinate System Integrity",
    constraint_test:
      "Reversing this would invalidate the separation of world-specific settings from global settings, leading to state corruption where multiple worlds could interfere with each other's configurations.",
    date: "2018-11-07",
    repo_id: "luanti-org/luanti",
  },
  {
    id: "luanti-org/luanti:pr:11014",
    source_number: 11014,
    title: "Send only relevant ItemStack meta fields to Client",
    type: "anti-decision",
    authority: "LizzyFleckenstein03",
    constraint_phrase: "Metadata transmission limit",
    quote:
      "this patch at least prevents lag from such items that are inside shulkers.",
    subsystem: "Network",
    constraint_class: "Networking / Lockstep Simulation",
    constraint_test:
      "Reversing this would break the integrity of the network protocol by allowing excessive metadata to be sent, which could lead to server crashes due to packet size limits.",
    date: "2021-09-04",
    repo_id: "luanti-org/luanti",
  },
  {
    id: "luanti-org/luanti:pr:11843",
    source_number: 11843,
    title: "Breaking world limits. Part 1",
    type: "anti-decision",
    authority: "proller",
    constraint_phrase: "Coordinate representation change",
    quote: "now by default all types stays s16 inside - nothing broken.",
    subsystem: "IO",
    constraint_class: "Coordinate System Integrity",
    constraint_test:
      "Reversing this would break all existing logic that relies on the current coordinate types (s16) and would invalidate any serialization or database logic that assumes these types.",
    date: "2022-04-10",
    repo_id: "luanti-org/luanti",
  },
  {
    id: "luanti-org/luanti:pr:13046",
    source_number: 13046,
    title: "SSCSM execution",
    type: "anti-decision",
    authority: "TurkeyMcMac",
    constraint_phrase: "Process isolation",
    quote: "The SSCSM process is designed to be restartable in the event of an error.",
    subsystem: "Engine",
    constraint_class: "State Validity / Lifecycle Integrity",
    constraint_test:
      "Reversing this would invalidate the security model that assumes untrusted code runs in a separate process.",
    date: "2023-05-14",
    repo_id: "luanti-org/luanti",
  },
  {
    id: "luanti-org/luanti:pr:12315",
    source_number: 12315,
    title: "Add world-independent storage directory for mods",
    type: "decision",
    authority: "rubenwardy",
    constraint_phrase: "forbids writing to mod directories",
    quote: "Modders should be dissuaded from storing data in the mod directory.",
    subsystem: "IO",
    constraint_class: "Mod / Content Compatibility",
    constraint_test:
      "Reversing this would invalidate the data integrity rules that prevent mods from conflicting with each other.",
    date: "2024-03-24",
    repo_id: "luanti-org/luanti",
  },
  {
    id: "luanti-org/luanti:pr:14343",
    source_number: 14343,
    title: "Ambient light and server control for it",
    type: "anti-decision",
    authority: "Andrey2470T",
    constraint_phrase: "ambient light calculation",
    quote:
      "This PR allows to add ambient light for environment per player that exists independently from the natural and artificial light sources.",
    subsystem: "Rendering",
    constraint_class: "State Validity / Lifecycle Integrity",
    constraint_test:
      "Reversing this would invalidate the ambient light calculations across all lighting systems.",
    date: "2024-11-18",
    repo_id: "luanti-org/luanti",
  },
  {
    id: "luanti-org/luanti:pr:15972",
    source_number: 15972,
    title: "lua_api.md: Mapblock-related and misc improvements",
    type: "decision",
    authority: "grorp",
    constraint_phrase: "mapblock lifecycle understanding",
    quote:
      "Decide that modders don't even need to know about these specifics to understand the mapblock status lifecycle.",
    subsystem: "IO",
    constraint_class: "State Validity / Lifecycle Integrity",
    constraint_test:
      "Reversing this would invalidate the assumptions made in the documentation regarding how mapblocks are loaded and their states.",
    date: "2025-04-03",
    repo_id: "luanti-org/luanti",
  },
  {
    id: "luanti-org/luanti:pr:14135",
    source_number: 14135,
    title: "Add persistent unique identifiers for objects",
    type: "decision",
    authority: "sfence",
    constraint_phrase: "Persistent unique identifiers",
    quote:
      "It is about a unique identity for multiple 'mobs:chicken' entities and keeps that identity the same with mapblock unloading, reloading, server restarting, etc.",
    subsystem: "Simulation",
    constraint_class: "Serialization / Schema Limits",
    constraint_test:
      "Reversing this would invalidate the entire entity management system that relies on unique identifiers for tracking entities across sessions.",
    date: "2025-07-09",
    repo_id: "luanti-org/luanti",
  },
  {
    id: "luanti-org/luanti:pr:14602",
    source_number: 14602,
    title: "Add API to cancel async jobs",
    type: "decision",
    authority: "y5nw",
    constraint_phrase: "job cancellation API",
    quote:
      "Canceling a job would break this and require manually iterating through the queue and removing the job.",
    subsystem: "Engine",
    constraint_class: "Mod / Content Compatibility",
    constraint_test:
      "Reversing this would invalidate the job cancellation logic, leading to potential race conditions and incorrect job execution states.",
    date: "2025-08-26",
    repo_id: "luanti-org/luanti",
  },
  {
    id: "luanti-org/luanti:pr:16212",
    source_number: 16212,
    title: "Add matrix & rotation Lua APIs",
    type: "anti-decision",
    authority: "appgurueu",
    constraint_phrase: "Lua API exposure",
    quote:
      "This PR exposes clean userdata wrappers around Irrlicht 4x4 matrices and rotation quaternions.",
    subsystem: "Engine",
    constraint_class: "Mod / Content Compatibility",
    constraint_test:
      "Reversing this would invalidate any existing mod that relies on the new Lua API for matrix and rotation operations.",
    date: "2025-08-31",
    repo_id: "luanti-org/luanti",
  },
  {
    id: "luanti-org/luanti:pr:16339",
    source_number: 16339,
    title: "[Take 2] Prevent MapBlocks in generation from being unloaded",
    type: "decision",
    authority: "repetitivestrain",
    constraint_phrase: "Prevent unloading during generation",
    quote:
      "Prevent issues arising from partial generation of MapChunks, which are liable to be regenerated completely when ungenerated MapBlocks within are encountered.",
    subsystem: "Simulation",
    constraint_class: "State Validity / Lifecycle Integrity",
    constraint_test:
      "Reversing this would invalidate the assumptions made in the map generation logic, potentially leading to state corruption where MapBlocks are accessed after being unloaded.",
    date: "2025-09-04",
    repo_id: "luanti-org/luanti",
  },
  {
    id: "luanti-org/luanti:pr:16397",
    source_number: 16397,
    title: "Permit invoking core.generate_decorations so as to generate biomes respecting the biome map",
    type: "decision",
    authority: "repetetivestrain",
    constraint_phrase: "Biome map dependency",
    quote:
      "This change enables such a callback to assume responsibility for generating decorations itself, presumably after structures are placed.",
    subsystem: "Simulation",
    constraint_class: "Mod / Content Compatibility",
    constraint_test:
      "Reversing this would invalidate the logic that allows Lua-generated structures to control decoration placement.",
    date: "2025-09-20",
    repo_id: "luanti-org/luanti",
  },
  {
    id: "luanti-org/luanti:pr:16529",
    source_number: 16529,
    title: "Option to make sky stars deterministic",
    type: "decision",
    authority: "fetsorn",
    constraint_phrase: "deterministic star generation",
    quote: "The star constellations are now based on a seed passed in StarParams.",
    subsystem: "Rendering",
    constraint_class: "Determinism / Replay Safety",
    constraint_test:
      "Reversing this would invalidate the logic that assumes star constellations can be generated randomly, leading to inconsistencies in player experiences.",
    date: "2025-11-22",
    repo_id: "luanti-org/luanti",
  },
  {
    id: "supertuxkart/stk-code:pr:2915",
    source_number: 2915,
    title: "Spelling: Wiimote, OK, BlueZ, HTTPS",
    type: "anti-decision",
    authority: "hiker",
    constraint_phrase: "URL handling in translations",
    quote:
      "the proper solution is to provide the url from STK, and not making it part of the translation.",
    subsystem: "IO",
    constraint_class: "Serialization / Schema Limits",
    constraint_test:
      "Reversing this would invalidate the logic that assumes URLs are handled as placeholders, which could lead to incorrect URL formatting in translations.",
    date: "2020-10-01",
    repo_id: "supertuxkart/stk-code",
  },
  {
    id: "supertuxkart/stk-code:pr:4918",
    source_number: 4918,
    title: "Improved soccer timing",
    type: "anti-decision",
    authority: "Athozus",
    constraint_phrase: "timing management constraint",
    quote:
      "it pauses the timing when a goal is scored, and unpauses it when game is relaunched.",
    subsystem: "Simulation",
    constraint_class: "State Validity / Lifecycle Integrity",
    constraint_test:
      "Reversing this would invalidate the timing logic that assumes the clock cannot be paused during gameplay.",
    date: "2023-11-12",
    repo_id: "supertuxkart/stk-code",
  },
  {
    id: "supertuxkart/stk-code:pr:5463",
    source_number: 5463,
    title: "Replace random_shuffle with std::shuffle",
    type: "decision",
    authority: "nyllet",
    constraint_phrase: "Random number generation",
    quote: "any changes in random generator may affect network multiplayer.",
    subsystem: "Network",
    constraint_class: "Determinism / Replay Safety",
    constraint_test:
      "Reversing this would break the assumptions made about random number generation in network multiplayer, potentially leading to desynchronized game states across clients.",
    date: "2025-07-19",
    repo_id: "supertuxkart/stk-code",
  },
];

export const REPOS = Array.from(new Set(SEED_DECISIONS.map((d) => d.repo_id)));

export function getDecisionsByRepo(repoId: string): Decision[] {
  return SEED_DECISIONS.filter((d) => d.repo_id === repoId).sort(
    (a, b) => new Date(a.date).getTime() - new Date(b.date).getTime()
  );
}
