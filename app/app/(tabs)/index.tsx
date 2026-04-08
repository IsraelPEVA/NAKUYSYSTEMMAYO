import { View, Text, Pressable } from 'react-native';
import { useGlobalStore } from '../../store/useGlobalStore';
import { router } from 'expo-router';
import { GaugePlaceholder } from '../index';

export default function TabsHome() {
  const { nivel, pct, flujo, valvula, toggleValvula } = useGlobalStore();

  return (
    <View className="flex-1 bg-[#0d0d0d] p-4 items-center justify-center">
      <GaugePlaceholder pct={pct} nivel={nivel} />
      <Text className="text-white text-2xl font-bold mb-4 text-center">Home Tabs</Text>
      <Text className="text-white mb-2">Flujo: {flujo.toFixed(1)} L/min</Text>
      <Pressable className="bg-blue-600 p-4 rounded-lg" onPress={toggleValvula}>
        <Text className="text-white font-bold">Toggle Válvula</Text>
      </Pressable>
      <Pressable className="bg-green-600 p-4 rounded-lg mt-4" onPress={() => router.push('/prototipo')}>
        <Text className="text-white font-bold">Prototipo</Text>
      </Pressable>
    </View>
  );
}
