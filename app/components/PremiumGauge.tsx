import React from 'react';
import { View, Text } from 'react-native';
import { AnimatedCircularProgress } from 'react-native-circular-progress';

interface PremiumGaugeProps {
  pct: number;
  nivel: number;
  size?: number;
}

export function PremiumGauge({ pct, nivel, size = 220 }: PremiumGaugeProps) {
  const getTintColor = (v: number) => {
    if (v > 75) return '#00e5ff'; // Primary Cyan
    if (v > 25) return '#3730a3'; // Secondary Indigo
    return '#ff3d57'; // Red
  };

  return (
    <View className="items-center justify-center p-4">
      <AnimatedCircularProgress
        size={size}
        width={15}
        fill={pct}
        tintColor={getTintColor(pct)}
        backgroundColor="#1a1a1a"
        rotation={0}
        lineCap="round"
      >
        {(fill) => (
          <View className="items-center justify-center">
            <Text className="text-4xl font-bold text-white">{nivel.toFixed(0)}L</Text>
            <Text className="text-lg text-gray-400 font-medium">{Math.round(fill)}%</Text>
          </View>
        )}
      </AnimatedCircularProgress>
    </View>
  );
}
