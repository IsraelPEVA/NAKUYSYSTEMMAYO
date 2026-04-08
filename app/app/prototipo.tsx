import { View, Text, TouchableOpacity, ScrollView } from 'react-native';
import { useRouter } from 'expo-router';
import { useGlobalStore, type GlobalState } from '../store/useGlobalStore';
import { PROTOTYPES } from '../../app/constants/index';

export default function PrototipoScreen() {
  const router = useRouter();
  const setPrototipo = useGlobalStore((state: GlobalState) => state.setPrototipo);

  const selectProto = (proto: 'Nakuy' | 'NakuyAdvanced' | 'NakuySmart') => {
    setPrototipo(proto);
    router.replace('/(tabs)');
  };

  return (
    <ScrollView className="flex-1 bg-[#0d0d0d] p-4">
      <Text className="text-white text-2xl font-bold mb-8 text-center">Selecciona Prototipo</Text>
      {(['Nakuy', 'NakuyAdvanced', 'NakuySmart'] as const).map(proto => (
        <TouchableOpacity key={proto} className="bg-[#1a1a1a] p-6 rounded-xl mb-4 border-2 border-gray-700" onPress={() => selectProto(proto)}>
          <Text className="text-white text-xl font-bold mb-2">{proto} {PROTOTYPES[proto].emoji}</Text>
          <Text className="text-gray-400">{PROTOTYPES[proto].desc}</Text>
        </TouchableOpacity>
      ))}
    </ScrollView>
  );
}
