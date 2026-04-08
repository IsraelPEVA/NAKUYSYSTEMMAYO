import { FlatList } from 'react-native/Libraries/Lists/FlatList';
import { View, Text, ScrollView } from 'react-native';
import { useGlobalStore } from '../../store/useGlobalStore';

export default function HistorialScreen() {
  const { historial, fetchNivel, consumo_hoy, consumo_semana } = useGlobalStore();

  return (
    <View className="flex-1 bg-[#0d0d0d] p-4">
      <Text className="text-white text-2xl font-bold mb-6 text-center">Historial</Text>
      
      <View className="bg-[#1a1a1a] p-4 rounded-lg mb-6">
        <Text className="text-[#00e5ff] font-bold text-lg mb-2">Consumo</Text>
        <Text className="text-white text-lg">Hoy: {consumo_hoy.toFixed(1)}L</Text>
        <Text className="text-white text-lg">Semana: {consumo_semana.toFixed(1)}L</Text>
      </View>

      <FlatList
        data={historial.slice(0, 50)} // Últimos 50
        keyExtractor={(_, i) => i.toString()}
        renderItem={({ item, index }) => (
          <View className="bg-[#1a1a1a] p-4 mb-2 rounded-lg">
            <Text className="text-white font-bold">
              {item.timestamp.slice(11, 16)} - {item.nivel.toFixed(1)}L ({item.flujo.toFixed(1)} lpm)
            </Text>
          </View>
        )}
        ListEmptyComponent={
          <Text className="text-gray-500 text-center mt-8">No hay datos de historial</Text>
        }
      />
    </View>
  );
}

