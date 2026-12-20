import {Composition, registerRoot} from 'remotion';
import {Intro} from './Intro';
import '@fontsource/anton/latin-400.css';
import '@fontsource-variable/archivo';
import '@fontsource/ibm-plex-mono/latin-600.css';
registerRoot(()=> <Composition id="Intro" component={Intro} width={1920} height={1080} durationInFrames={1080} fps={30}/>);
