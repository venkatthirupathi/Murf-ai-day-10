// import React, { useMemo } from 'react';
// import { Track } from 'livekit-client';
// import { AnimatePresence, motion } from 'motion/react';
// import {
//   BarVisualizer,
//   type TrackReference,
//   VideoTrack,
//   useLocalParticipant,
//   useTracks,
//   useVoiceAssistant,
// } from '@livekit/components-react';
// import { cn } from '@/lib/utils';

// const MotionContainer = motion.create('div');

// const ANIMATION_TRANSITION = {
//   type: 'spring',
//   stiffness: 675,
//   damping: 75,
//   mass: 1,
// };

// const classNames = {
//   // GRID
//   // 2 Columns x 3 Rows
//   grid: [
//     'h-full w-full',
//     'grid gap-x-2 place-content-center',
//     'grid-cols-[1fr_1fr] grid-rows-[90px_1fr_90px]',
//   ],
//   // Agent
//   // chatOpen: true,
//   // hasSecondTile: true
//   // layout: Column 1 / Row 1
//   // align: x-end y-center
//   agentChatOpenWithSecondTile: ['col-start-1 row-start-1', 'self-center justify-self-end'],
//   // Agent
//   // chatOpen: true,
//   // hasSecondTile: false
//   // layout: Column 1 / Row 1 / Column-Span 2
//   // align: x-center y-center
//   agentChatOpenWithoutSecondTile: ['col-start-1 row-start-1', 'col-span-2', 'place-content-center'],
//   // Agent
//   // chatOpen: false
//   // layout: Column 1 / Row 1 / Column-Span 2 / Row-Span 3
//   // align: x-center y-center
//   agentChatClosed: ['col-start-1 row-start-1', 'col-span-2 row-span-3', 'place-content-center'],
//   // Second tile
//   // chatOpen: true,
//   // hasSecondTile: true
//   // layout: Column 2 / Row 1
//   // align: x-start y-center
//   secondTileChatOpen: ['col-start-2 row-start-1', 'self-center justify-self-start'],
//   // Second tile
//   // chatOpen: false,
//   // hasSecondTile: false
//   // layout: Column 2 / Row 2
//   // align: x-end y-end
//   secondTileChatClosed: ['col-start-2 row-start-3', 'place-content-end'],
// };

// export function useLocalTrackRef(source: Track.Source) {
//   const { localParticipant } = useLocalParticipant();
//   const publication = localParticipant.getTrackPublication(source);
//   const trackRef = useMemo<TrackReference | undefined>(
//     () => (publication ? { source, participant: localParticipant, publication } : undefined),
//     [source, publication, localParticipant]
//   );
//   return trackRef;
// }

// interface TileLayoutProps {
//   chatOpen: boolean;
// }

// export function TileLayout({ chatOpen }: TileLayoutProps) {
//   const {
//     state: agentState,
//     audioTrack: agentAudioTrack,
//     videoTrack: agentVideoTrack,
//   } = useVoiceAssistant();
//   const [screenShareTrack] = useTracks([Track.Source.ScreenShare]);
//   const cameraTrack: TrackReference | undefined = useLocalTrackRef(Track.Source.Camera);

//   const isCameraEnabled = cameraTrack && !cameraTrack.publication.isMuted;
//   const isScreenShareEnabled = screenShareTrack && !screenShareTrack.publication.isMuted;
//   const hasSecondTile = isCameraEnabled || isScreenShareEnabled;

//   const animationDelay = chatOpen ? 0 : 0.15;
//   const isAvatar = agentVideoTrack !== undefined;
//   const videoWidth = agentVideoTrack?.publication.dimensions?.width ?? 0;
//   const videoHeight = agentVideoTrack?.publication.dimensions?.height ?? 0;

//   return (
//     <div className="pointer-events-none fixed inset-x-0 top-8 bottom-32 z-50 md:top-12 md:bottom-40">
//       <div className="relative mx-auto h-full max-w-2xl px-4 md:px-0">
//         <div className={cn(classNames.grid)}>
//           {/* Agent */}
//           <div
//             className={cn([
//               'grid',
//               !chatOpen && classNames.agentChatClosed,
//               chatOpen && hasSecondTile && classNames.agentChatOpenWithSecondTile,
//               chatOpen && !hasSecondTile && classNames.agentChatOpenWithoutSecondTile,
//             ])}
//           >
//             <AnimatePresence mode="popLayout">
//               {!isAvatar && (
//                 // Audio Agent
//                 <MotionContainer
//                   key="agent"
//                   layoutId="agent"
//                   initial={{
//                     opacity: 0,
//                     scale: 0,
//                   }}
//                   animate={{
//                     opacity: 1,
//                     scale: chatOpen ? 1 : 5,
//                   }}
//                   transition={{
//                     ...ANIMATION_TRANSITION,
//                     delay: animationDelay,
//                   }}
//                   className={cn(
//                     'bg-background aspect-square h-[90px] rounded-md border border-transparent transition-[border,drop-shadow]',
//                     chatOpen && 'border-input/50 drop-shadow-lg/10 delay-200'
//                   )}
//                 >
//                   <BarVisualizer
//                     barCount={5}
//                     state={agentState}
//                     options={{ minHeight: 5 }}
//                     trackRef={agentAudioTrack}
//                     className={cn('flex h-full items-center justify-center gap-1')}
//                   >
//                     <span
//                       className={cn([
//                         'bg-muted min-h-2.5 w-2.5 rounded-full',
//                         'origin-center transition-colors duration-250 ease-linear',
//                         'data-[lk-highlighted=true]:bg-foreground data-[lk-muted=true]:bg-muted',
//                       ])}
//                     />
//                   </BarVisualizer>
//                 </MotionContainer>
//               )}

//               {isAvatar && (
//                 // Avatar Agent
//                 <MotionContainer
//                   key="avatar"
//                   layoutId="avatar"
//                   initial={{
//                     scale: 1,
//                     opacity: 1,
//                     maskImage:
//                       'radial-gradient(circle, rgba(0, 0, 0, 1) 0, rgba(0, 0, 0, 1) 20px, transparent 20px)',
//                     filter: 'blur(20px)',
//                   }}
//                   animate={{
//                     maskImage:
//                       'radial-gradient(circle, rgba(0, 0, 0, 1) 0, rgba(0, 0, 0, 1) 500px, transparent 500px)',
//                     filter: 'blur(0px)',
//                     borderRadius: chatOpen ? 6 : 12,
//                   }}
//                   transition={{
//                     ...ANIMATION_TRANSITION,
//                     delay: animationDelay,
//                     maskImage: {
//                       duration: 1,
//                     },
//                     filter: {
//                       duration: 1,
//                     },
//                   }}
//                   className={cn(
//                     'overflow-hidden bg-black drop-shadow-xl/80',
//                     chatOpen ? 'h-[90px]' : 'h-auto w-full'
//                   )}
//                 >
//                   <VideoTrack
//                     width={videoWidth}
//                     height={videoHeight}
//                     trackRef={agentVideoTrack}
//                     className={cn(chatOpen && 'size-[90px] object-cover')}
//                   />
//                 </MotionContainer>
//               )}
//             </AnimatePresence>
//           </div>

//           <div
//             className={cn([
//               'grid',
//               chatOpen && classNames.secondTileChatOpen,
//               !chatOpen && classNames.secondTileChatClosed,
//             ])}
//           >
//             {/* Camera & Screen Share */}
//             <AnimatePresence>
//               {((cameraTrack && isCameraEnabled) || (screenShareTrack && isScreenShareEnabled)) && (
//                 <MotionContainer
//                   key="camera"
//                   layout="position"
//                   layoutId="camera"
//                   initial={{
//                     opacity: 0,
//                     scale: 0,
//                   }}
//                   animate={{
//                     opacity: 1,
//                     scale: 1,
//                   }}
//                   exit={{
//                     opacity: 0,
//                     scale: 0,
//                   }}
//                   transition={{
//                     ...ANIMATION_TRANSITION,
//                     delay: animationDelay,
//                   }}
//                   className="drop-shadow-lg/20"
//                 >
//                   <VideoTrack
//                     trackRef={cameraTrack || screenShareTrack}
//                     width={(cameraTrack || screenShareTrack)?.publication.dimensions?.width ?? 0}
//                     height={(cameraTrack || screenShareTrack)?.publication.dimensions?.height ?? 0}
//                     className="bg-muted aspect-square w-[90px] rounded-md object-cover"
//                   />
//                 </MotionContainer>
//               )}
//             </AnimatePresence>
//           </div>
//         </div>
//       </div>
//     </div>
//   );
// }
'use client';

import React, { useEffect, useMemo, useRef } from 'react';
import { Track } from 'livekit-client';
import { AnimatePresence, motion } from 'motion/react';
import {
  type TrackReference,
  VideoTrack,
  useLocalParticipant,
  useTracks,
  useVoiceAssistant,
} from '@livekit/components-react';
import { cn } from '@/lib/utils';

const MotionContainer = motion.create('div');

const ANIMATION_TRANSITION = {
  type: 'spring',
  stiffness: 800,
  damping: 50,
  mass: 1,
};

const classNames = {
  grid: [
    'h-full w-full',
    'grid gap-x-4 place-content-center',
    'grid-cols-[1fr_1fr] grid-rows-[60px_1fr_60px]',
  ],
  agentChatOpenWithSecondTile: ['col-start-1 row-start-1', 'self-center justify-self-end'],
  agentChatOpenWithoutSecondTile: ['col-start-1 row-start-1', 'col-span-2', 'place-content-center'],
  agentChatClosed: ['col-start-1 row-start-1', 'col-span-2 row-span-3', 'place-content-center'],
  secondTileChatOpen: ['col-start-2 row-start-1', 'self-center justify-self-start'],
  secondTileChatClosed: ['col-start-2 row-start-3', 'place-content-end'],
};

export function useLocalTrackRef(source: Track.Source) {
  const { localParticipant } = useLocalParticipant();
  const publication = localParticipant.getTrackPublication(source);
  const trackRef = useMemo<TrackReference | undefined>(
    () => (publication ? { source, participant: localParticipant, publication } : undefined),
    [source, publication, localParticipant]
  );
  return trackRef;
}

/**
 * Custom ECG/Oscilloscope Visualizer
 * Renders the audio waveform as a continuous line graph.
 */
const ECGVisualizer = ({
  trackRef,
  className,
}: {
  trackRef?: TrackReference;
  className?: string;
}) => {
  const canvasRef = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    // Check if we have a valid track and it has a mediaStreamTrack accessible
    if (!canvas || !trackRef?.publication?.track) return;

    const track = trackRef.publication.track;
    if (!track.mediaStreamTrack) return;

    // 1. Setup Web Audio API
    const stream = new MediaStream([track.mediaStreamTrack]);
    const AudioContextClass = window.AudioContext || (window as any).webkitAudioContext;
    const audioContext = new AudioContextClass();
    const analyser = audioContext.createAnalyser();
    const source = audioContext.createMediaStreamSource(stream);

    // 2. Config Analyser
    analyser.fftSize = 2048; // Higher resolution for smoother line
    source.connect(analyser);

    const bufferLength = analyser.frequencyBinCount;
    const dataArray = new Uint8Array(bufferLength);

    let animationId: number;

    // 3. Draw Loop
    const draw = () => {
      animationId = requestAnimationFrame(draw);

      analyser.getByteTimeDomainData(dataArray);

      const ctx = canvas.getContext('2d');
      if (!ctx) return;

      const width = canvas.width;
      const height = canvas.height;

      // Clear canvas
      ctx.clearRect(0, 0, width, height);

      // Draw Grid (Optional, subtle background)
      ctx.lineWidth = 1;
      
      // Draw Waveform
      ctx.lineWidth = 2; // Thinner for precise medical look
      ctx.strokeStyle = '#10b981'; // Emerald-500
      ctx.shadowBlur = 4;
      ctx.shadowColor = '#10b981'; // Glow effect

      ctx.beginPath();

      const sliceWidth = (width * 1.0) / bufferLength;
      let x = 0;

      for (let i = 0; i < bufferLength; i++) {
        const v = dataArray[i] / 128.0; // Normalizes to 0-2 (1 is center)
        const y = (v * height) / 2;

        if (i === 0) {
          ctx.moveTo(x, y);
        } else {
          ctx.lineTo(x, y);
        }

        x += sliceWidth;
      }

      ctx.lineTo(canvas.width, canvas.height / 2);
      ctx.stroke();
    };

    draw();

    return () => {
      cancelAnimationFrame(animationId);
      source.disconnect();
      analyser.disconnect();
      audioContext.close();
    };
  }, [trackRef]);

  return <canvas ref={canvasRef} className={className} width={300} height={150} />;
};

interface TileLayoutProps {
  chatOpen: boolean;
}

export function TileLayout({ chatOpen }: TileLayoutProps) {
  const {
    state: agentState,
    audioTrack: agentAudioTrack,
    videoTrack: agentVideoTrack,
  } = useVoiceAssistant();
  const [screenShareTrack] = useTracks([Track.Source.ScreenShare]);
  const cameraTrack: TrackReference | undefined = useLocalTrackRef(Track.Source.Camera);

  const isCameraEnabled = cameraTrack && !cameraTrack.publication.isMuted;
  const isScreenShareEnabled = screenShareTrack && !screenShareTrack.publication.isMuted;
  const hasSecondTile = isCameraEnabled || isScreenShareEnabled;

  const animationDelay = chatOpen ? 0 : 0.15;
  const isAvatar = agentVideoTrack !== undefined;
  const videoWidth = agentVideoTrack?.publication.dimensions?.width ?? 0;
  const videoHeight = agentVideoTrack?.publication.dimensions?.height ?? 0;

  return (
    <div className="pointer-events-none fixed inset-x-0 top-8 bottom-32 z-50 md:top-12 md:bottom-40">
      <div className="relative mx-auto h-full max-w-4xl px-4 md:px-0">
        <div className={cn(classNames.grid)}>
          {/* Agent */}
          <div
            className={cn([
              'grid transition-all duration-500 ease-spring',
              !chatOpen && classNames.agentChatClosed,
              chatOpen && hasSecondTile && classNames.agentChatOpenWithSecondTile,
              chatOpen && !hasSecondTile && classNames.agentChatOpenWithoutSecondTile,
            ])}
          >
            <AnimatePresence mode="popLayout">
              {!isAvatar && (
                // Audio Agent
                <MotionContainer
                  key="agent"
                  layoutId="agent"
                  initial={{ opacity: 0, scale: 0.8, filter: 'blur(10px)' }}
                  animate={{ opacity: 1, scale: chatOpen ? 1 : 1.2, filter: 'blur(0px)' }}
                  transition={{ ...ANIMATION_TRANSITION, delay: animationDelay }}
                  className={cn(
                    'relative overflow-hidden',
                    // ECG Style: Dark background, thin sharp border
                    'bg-black/95 backdrop-blur-md',
                    'border border-emerald-500/30',
                    'shadow-[0_0_15px_-3px_rgba(16,185,129,0.2)]', // Emerald glow
                    chatOpen ? 'h-[60px] w-[60px] rounded-lg' : 'h-[120px] w-[120px] rounded-xl'
                  )}
                >
                  <div className="absolute inset-0 z-0 opacity-20" style={{
                    backgroundImage: `linear-gradient(rgba(16, 185, 129, 0.3) 1px, transparent 1px), linear-gradient(90deg, rgba(16, 185, 129, 0.3) 1px, transparent 1px)`,
                    backgroundSize: '10px 10px'
                  }}></div>
                  <ECGVisualizer
                    trackRef={agentAudioTrack}
                    className="relative z-10 h-full w-full"
                  />
                </MotionContainer>
              )}

              {isAvatar && (
                // Avatar Agent
                <MotionContainer
                  key="avatar"
                  layoutId="avatar"
                  initial={{
                    scale: 1,
                    opacity: 1,
                    maskImage: 'radial-gradient(circle, black 0%, transparent 0%)',
                  }}
                  animate={{
                    maskImage: chatOpen
                      ? 'radial-gradient(circle, black 100%, transparent 100%)'
                      : 'radial-gradient(circle, black 60%, transparent 70%)',
                    borderRadius: chatOpen ? 8 : 12,
                  }}
                  transition={{
                    ...ANIMATION_TRANSITION,
                    delay: animationDelay,
                    maskImage: { duration: 0.8 },
                  }}
                  className={cn(
                    'relative overflow-hidden bg-black',
                    'border border-emerald-500/20 shadow-[0_0_15px_-3px_rgba(16,185,129,0.1)]',
                    chatOpen 
                      ? 'h-[60px] w-[60px]' 
                      : 'h-auto w-full max-w-[400px] aspect-video'
                  )}
                >
                  <VideoTrack
                    width={videoWidth}
                    height={videoHeight}
                    trackRef={agentVideoTrack}
                    className={cn(
                      'h-full w-full object-cover opacity-90 grayscale-[0.2]',
                      chatOpen ? 'scale-110' : 'scale-100'
                    )}
                  />
                </MotionContainer>
              )}
            </AnimatePresence>
          </div>

          <div
            className={cn([
              'grid transition-all duration-500',
              chatOpen && classNames.secondTileChatOpen,
              !chatOpen && classNames.secondTileChatClosed,
            ])}
          >
            {/* Camera & Screen Share */}
            <AnimatePresence>
              {(cameraTrack && isCameraEnabled || screenShareTrack && isScreenShareEnabled) && (
                <MotionContainer
                  key="camera"
                  layout="position"
                  layoutId="camera"
                  initial={{ opacity: 0, scale: 0.8, y: 20 }}
                  animate={{ opacity: 1, scale: 1, y: 0 }}
                  exit={{ opacity: 0, scale: 0.8, y: 20 }}
                  transition={{ ...ANIMATION_TRANSITION, delay: animationDelay }}
                  className={cn(
                    'relative overflow-hidden',
                    'shadow-lg shadow-black/40',
                    'border border-neutral-800 bg-neutral-900',
                    'h-[60px] w-[60px] rounded-lg'
                  )}
                >
                  <VideoTrack
                    trackRef={cameraTrack || screenShareTrack}
                    width={(cameraTrack || screenShareTrack)?.publication.dimensions?.width ?? 0}
                    height={(cameraTrack || screenShareTrack)?.publication.dimensions?.height ?? 0}
                    className="h-full w-full object-cover grayscale-[0.1]"
                  />
                  {/* Status Indicator */}
                  <div className="absolute bottom-1 right-1 h-1.5 w-1.5 rounded-full bg-emerald-500 shadow-[0_0_4px_rgba(16,185,129,1)]" />
                </MotionContainer>
              )}
            </AnimatePresence>
          </div>
        </div>
      </div>
    </div>
  );
}