import { View, Text, TouchableOpacity, ScrollView } from 'react-native';
import { useRouter } from 'expo-router';
import { useGlobalStore, type GlobalState } from '../store/useGlobalStore';
import { PROTOTYPES } from '../constants';
import { GlassCard } from '../components/GlassCard';
import { Ionicons } from '@expo/vector-icons';

export default function PrototipoScreen() {
  const router = useRouter();
  const setPrototipo = useGlobalStore((state: GlobalState) => state.setPrototipo);

  const selectProto = (proto: 'Nakuy Core' | 'NakuyAdvanced' | 'NakuySmart') => {
    setPrototipo(proto);
    router.replace('/(tabs)');
  };

  return (
    <View className="flex-1 bg-fondo p-6">
      <View className="mt-12 mb-8">
        <Text className="text-white text-3xl font-bold">Configuración</Text>
        <Text className="text-gray-400 text-lg">Selecciona tu modelo Nakuy</Text>
      </View>

      <ScrollView showsVerticalScrollIndicator={false}>
        {(['Nakuy Core', 'NakuyAdvanced', 'NakuySmart'] as const).map(proto => (
          <TouchableOpacity 
            key={proto} 
            activeOpacity={0.8}
            onPress={() => selectProto(proto)}
            className="mb-4"
          >
            <GlassCard className="p-6 flex-row items-center">
              <View className="bg-primary/20 p-4 rounded-2xl mr-4">
                <Text className="text-2xl">{PROTOTYPES[proto].emoji}</Text>
              </View>
              <View className="flex-1">
                <Text className="text-white text-xl font-bold">{proto}</Text>
                <Text className="text-gray-400 text-sm" numberOfLines={2}>{PROTOTYPES[proto].desc}</Text>
              </View>
              <Ionicons name="chevron-forward" size={20} color="#666" />
            </GlassCard>
          </TouchableOpacity>
        ))}
      </ScrollView>

      <Text className="text-gray-600 text-center mb-4 italic">
        Puedes cambiar esto después en ajustes.
      </Text>
    </View>
  );
}
