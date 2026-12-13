// The shot plan: ONE format for every style. Python (studio/compiler.py) writes it, every style renders it.
// Every id below is a closed vocabulary: studio/compiler.py maps anything else onto the nearest valid id.

export type Style = '2d' | 'anime' | '3d' | 'toon' | 'kahani';

export type Place =
  | 'bedroom'
  | 'living_room'
  | 'kitchen'
  | 'office'
  | 'classroom'
  | 'cafe'
  | 'therapy_room'
  | 'park'
  | 'city_street'
  | 'rooftop'
  | 'beach'
  | 'forest'
  | 'bus_stop'
  | 'mind_space'
  // story places (kids' stories and any tale set in a small town, a court or the outdoors)
  | 'village'
  | 'mountain'
  | 'palace'
  | 'cricket_ground'
  | 'launch_pad'
  | 'lake'
  // palace inner rooms
  | 'treasury'
  | 'royal_kitchen'
  | 'corridor'
  | 'royal_chamber'
  | 'storeroom';

export type TimeOfDay = 'day' | 'evening' | 'night' | 'dawn';

export type Pose =
  | 'stand'
  | 'sit'
  | 'walk'
  | 'lie'
  | 'hug_self'
  | 'head_in_hands'
  | 'breathe'
  | 'wave'
  | 'point'
  | 'phone'
  | 'talk'
  | 'cheer'
  | 'hug'
  | 'work' // hammering / pulling / digging: one arm swings up and strikes down
  | 'run' // a fast run: long strides, pumping arms, leaning in (give the actor a `to` to cross the set)
  | 'crouch' // bent down low, hands reaching to the floor (picking something up, hiding, peering)
  | 'stroke_beard'; // one hand rubbing the chin/beard (thinking, or a guilty brush)

export type Expression =
  | 'neutral'
  | 'happy'
  | 'sad'
  | 'anxious'
  | 'calm'
  | 'surprised'
  | 'tired'
  | 'angry'
  | 'hopeful';

export type Shot = 'wide' | 'medium' | 'close';
export type Move = 'static' | 'push_in' | 'pull_out' | 'pan_left' | 'pan_right' | 'drift';

export type Fx =
  | 'rain'
  | 'snow'
  | 'sparkles'
  | 'petals'
  | 'dust'
  | 'thought_cloud'
  | 'heart_glow'
  | 'storm_cloud'
  | 'speed_lines'
  | 'light_rays';

export type OverlayKind = 'none' | 'title' | 'keypoint' | 'breath' | 'quote' | 'list' | 'stat';

/** story props: objects the story needs on screen (drawn in front of the set, behind or beside the cast) */
export type PropId =
  | 'coin'
  | 'stumps'
  | 'bat'
  | 'ball'
  | 'newspapers'
  | 'birds'
  | 'rocket'
  | 'airplane'
  | 'hammer'
  | 'rocks'
  | 'pot_fire'
  | 'diya'
  | 'chest'
  | 'bucket'
  | 'books'
  | 'trophy'
  | 'crowd'
  | 'plants'
  | 'stars'
  | 'cart'
  | 'chalk_line' // label 'two': a second, longer line is drawn beside it
  | 'camel' // walks slowly to the right
  | 'kite' // flown from the hand of the actor at this x; label 'cut' = string cut, it drifts away; 'many' = more kites in the sky
  | 'bonfire' // a big festival bonfire (Lohri) with rising sparks
  | 'pass' // not drawn: tells the mountain set to show the path cut clean through
  | 'onion' // a (half-eaten) onion lying on the floor, a glinting clue
  | 'flour' // white powder spilled on the floor with footprints in it, a clue
  | 'coins_spill' // a tipped-over kalash with gold coins pouring out (and two onions)
  | 'board' // a chopping board with onions and a knife
  | 'laddoos' // a brass plate piled with laddoos
  | 'hawan' // a square hawan kund with flames and a kalash beside it
  | 'lock'; // a big padlock on a door (someone locked in) // not drawn: tells the mountain set to show the path cut clean through

export type Prop = {id: PropId; x: number; s?: number; label?: string};

export type Word = {w: string; s: number; e: number};

export type Look = {
  skin: string;
  hair: string;
  hairStyle: 'short' | 'bob' | 'long' | 'bun' | 'curly' | 'spiky' | 'bald' | 'receding';
  top: string;
  bottom: string;
  accent: string;
  body: 'slim' | 'average' | 'round';
  height: number; // 0.85..1.1 relative
  glasses?: boolean;
  beard?: boolean;
  // toon style only (other styles ignore them)
  head?: 'round' | 'square' | 'oval' | 'wide' | 'tall';
  outfit?: 'tee' | 'shirt' | 'hoodie' | 'kurti' | 'saree';
  mustache?: boolean;
  bindi?: boolean;
  earrings?: boolean;
  // kahani style only
  hat?: 'none' | 'crown' | 'turban' | 'cap' | 'gamchha' | 'topi'; // topi = a tall Mughal-court cap (courtiers)
  plume?: boolean; // a jewelled kalgi on the turban: Birbal's alone
  kid?: boolean; // a child: shorter, bigger head
  pattern?: 'plain' | 'checks' | 'stripes';
  anklets?: boolean; // silver ghungroo anklets that jingle when the feet move
  ghost?: boolean; // a pale glow and a hovering sway (a 'ghost' in a white sheet of flour)
};

export type CastMember = {id: string; name: string; look: Look};

export type Actor = {
  id: string;
  x: number; // 0..1 across the set's story band
  pose: Pose;
  expression: Expression;
  facing: 'left' | 'right' | 'front';
  talking: boolean;
  /** absolute seconds this actor's mouth moves (the words they speak in this beat) */
  speech?: Array<[number, number]>;
  /** kahani style: an object in the hand (pose 'work' holds a hammer unless told otherwise) */
  hold?: Hold;
  /** walks (or runs, with pose 'run') from x to this x during the beat; values past 0..1 enter/leave the frame */
  to?: number;
  /** when the walk starts, as a fraction of the beat (default 0) */
  walkAt?: number;
};

export type Hold =
  | 'bat'
  | 'hammer'
  | 'newspaper'
  | 'coin'
  | 'rope'
  | 'book'
  | 'pot' // a matka balanced on the head
  | 'javelin'
  | 'egg'
  | 'lamp' // a lit diya carried in the hand
  | 'onion' // a half-eaten onion
  | 'knife' // a kitchen knife (with pose 'work' it chops)
  | 'kalash' // a brass kalash hugged at the chest
  | 'kalash_tip' // a kalash tipped upside down, coins pouring out
  | 'pinch' // a pinch of white powder on the fingertips
  | 'laddoo' // a laddoo
  | 'flower' // a marigold held up to show
  | 'rose' // a red rose held up to show
  | 'lotus' // a pink lotus held up to show
  | 'cotton' // a cotton boll (kapas) held up to show
  | 'potli' // a little cloth bag hanging from the hand
  | 'scroll'; // a half-unrolled royal scroll held out

/** a sound effect at an absolute time; 2D styles also draw its sound-word (छन! खन! धड़ाम!) */
export type SfxId = 'anklet' | 'growl' | 'clink' | 'coins' | 'thud' | 'creak' | 'laugh' | 'gasp' | 'footsteps' | 'chop' | 'knock' | 'lock' | 'smash';
export type Sfx = {id: SfxId; t: number; x?: number; word?: string};

/** stat = a label (text) over one big value (items[0]), e.g. "बाईस साल" / "₹1" */
export type Overlay = {kind: OverlayKind; text?: string; items?: string[]};

export type Beat = {
  start: number;
  end: number;
  text: string;
  place: Place;
  time: TimeOfDay;
  cast: Actor[];
  shot: Shot;
  move: Move;
  focus?: string; // actor id the camera frames (close/medium)
  overlay: Overlay;
  fx: Fx[];
  mood: 'calm' | 'hopeful' | 'tense' | 'sad' | 'upbeat' | 'mystery';
  cut: 'cut' | 'fade' | 'wipe';
  props?: Prop[];
  /** kahani style: show the spoken line in a speech bubble over the speaker (dialogue beats) */
  bubble?: string;
  /** sound effects in this beat (absolute seconds) */
  sfx?: Sfx[];
};

export type Plan = {
  id: string;
  style: Style;
  fps: number;
  width: number;
  height: number;
  duration: number;
  title: string;
  palette: string; // palette id (see core/palette.ts)
  cast: CastMember[];
  beats: Beat[];
  words: Word[];
  captions: boolean;
  brand: string;
  endcard: {
    seconds: number;
    question: string;
    follow: string;
    help: string;
  };
  audio?: string; // optional: file in public/ for Studio preview (final renders are muted, audio muxed later)
  labels?: {breathIn: string; breathOut: string}; // on-screen words in the video's language (English when absent)
  tag?: string; // small label top-left, e.g. "सच्ची कहानी"
};
