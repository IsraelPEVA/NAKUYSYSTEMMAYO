import { FlatList, View, Text, ScrollView } from 'react-native';
import { useGlobalStore } from '../../store/useGlobalStore';
import { useEffect } from 'react';
import { Ionicons } from '@expo/vector-icons';
import { GlassCard } from '../../components/GlassCard';

export default function HistorialScreen() {
  const { historial, fetchHistorial, fetchPrediccion, consumo_hoy, consumo_semana } = useGlobalStore();

  useEffect(() => {
    fetchHistorial();
    fetchPrediccion();
  }, []);

  return (
    <View className="flex-1 bg-fondo p-4">
      <Text className="text-white text-3xl font-bold mb-6 mt-4">Historial</Text>
      
      <View className="flex-row gap-4 mb-6">
        <GlassCard className="flex-1">
          <Text className="text-gray-400 text-xs uppercase font-bold">Consumo Hoy</Text>
          <View className="flex-row items-baseline mt-1">
            <Text className="text-primary text-2xl font-bold">{consumo_hoy.toFixed(1)}</Text>
            <Text className="text-gray-500 text-xs ml-1">Litros</Text>
          </View>
        </GlassCard>
        
        <GlassCard className="flex-1">
          <Text className="text-gray-400 text-xs uppercase font-bold">Semana</Text>
          <View className="flex-row items-baseline mt-1">
            <Text className="text-white text-2xl font-bold">{consumo_semana.toFixed(1)}</Text>
            <Text className="text-gray-500 text-xs ml-1">Litros</Text>
          </View>
        </GlassCard>
      </View>

      <Text className="text-gray-400 font-bold mb-2 ml-1">LÍNEA DE TIEMPO</Text>

      <FlatList
        data={historial.slice(0, 50)}
        keyExtractor={(_, i) => i.toString()}
        // @ts-ignore
        showsVerticalScrollIndicator={false}
        renderItem={({ item }) => (
          <GlassCard className="flex-row items-center justify-between py-3">
            <View className="flex-row items-center">
              <View className="bg-primary/20 p-2 rounded-full mr-3">
                <Ionicons name="water" size={16} color="#00e5ff" />
              </View>
              <View>
                <Text className="text-white font-bold">{item.nivel.toFixed(1)} L</Text>
                <Text className="text-gray-500 text-xs">{item.timestamp.slice(11, 16)}</Text>
              </View>
            </View>
            <View className="items-end">
              <Text className="text-secondary font-bold">{item.flujo.toFixed(1)} lpm</Text>
              <Text className="text-gray-500 text-[10px]">FLUJO</Text>
            </View>
          </GlassCard>
        )}
        ListEmptyComponent={
          <View className="items-center justify-center mt-10">
            <Text className="text-gray-600">No hay registros disponibles</Text>
          </View>
        }
      />
    </View>
  );
}

