import { View, Text } from 'react-native';
import { AnimatedCircularProgress } from 'react-native-circular-progress';

interface GaugeProps {
  pct: number;
  nivel: number;
}

export function Gauge({ pct, nivel }: GaugeProps) {
  const fill = Math.min(pct, 100);
  const color = fill > 80 ? '#00e676' : fill > 50 ? '#ffeb3b' : '#ff5722';

  return (
    <View className="items-center">
      <AnimatedCircularProgress
        size={200}
        width={20}
        fill={fill}
        tintColor={color}
        backgroundColor="#1a1a1a"
        rotation={0}
        lineCap="round"
      >
        {() => (
          <Text className="text-3xl font-bold text-white text-center mt-2">
            {nivel.toFixed(0)}L
          </Text>
        )}
      </AnimatedCircularProgress>
      <Text className="text-white mt-2 text-lg">
        {fill.toFixed(0)}%
      </Text>
    </View>
  );
}

