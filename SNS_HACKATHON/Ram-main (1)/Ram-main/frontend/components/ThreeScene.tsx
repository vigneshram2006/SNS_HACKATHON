"use client";

import { Canvas, useFrame } from '@react-three/fiber';
import { OrbitControls, Sphere, MeshDistortMaterial } from '@react-three/drei';
import { useRef, useMemo } from 'react';
import * as THREE from 'three';

function AnimatedSphere() {
    const meshRef = useRef<THREE.Mesh>(null!);

    useFrame((state) => {
        const t = state.clock.getElapsedTime();
        if (meshRef.current) {
            meshRef.current.rotation.y = t * 0.2;
            meshRef.current.rotation.x = t * 0.1;
        }
    });

    return (
        <Sphere ref={meshRef} args={[1, 100, 200]} scale={2.5}>
            <MeshDistortMaterial
                color="#22d3ee"
                distort={0.4}
                speed={2}
                roughness={0}
                metalness={0.8}
                wireframe={true}
            />
        </Sphere>
    );
}

function Particles() {
    const count = 2000;
    const positions = useMemo(() => {
        const arr = new Float32Array(count * 3);
        for (let i = 0; i < count; i++) {
            arr[i * 3] = (Math.random() - 0.5) * 15;
            arr[i * 3 + 1] = (Math.random() - 0.5) * 15;
            arr[i * 3 + 2] = (Math.random() - 0.5) * 15;
        }
        return arr;
    }, []);

    return (
        <points>
            <bufferGeometry>
                <bufferAttribute
                    attach="attributes-position"
                    args={[positions, 3]}
                    count={positions.length / 3}
                    array={positions}
                    itemSize={3}
                />
            </bufferGeometry>
            <pointsMaterial
                size={0.03}
                sizeAttenuation
                color="#818cf8"
                transparent
                opacity={0.8}
                blending={THREE.AdditiveBlending}
            />
        </points>
    );
}

export default function ThreeScene() {
    return (
        <div className="absolute inset-0 w-full h-[600px] z-0 overflow-hidden pointer-events-none">
            <Canvas camera={{ position: [0, 0, 5], fov: 75 }}>
                <ambientLight intensity={0.5} />
                <pointLight position={[10, 10, 10]} intensity={1} color="#4f46e5" />
                <AnimatedSphere />
                <Particles />
                <OrbitControls enableZoom={false} autoRotate autoRotateSpeed={0.5} />
            </Canvas>
        </div>
    );
}
