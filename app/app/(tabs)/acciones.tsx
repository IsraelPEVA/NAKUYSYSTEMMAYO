import React from 'react';
import { FlatList, View, Text } from 'react-native';
import { useGlobalStore } from '../../store/useGlobalStore';
import { Ionicons } from '@expo/vector-icons';
import { GlassCard } from '../../components/GlassCard';

export default function AccionesScreen() {
  const { historial_acciones } = useGlobalStore();

  return (
    <View className="flex-1 bg-fondo p-4">
      <View className="mt-12 mb-6">
        <Text className="text-white text-3xl font-black">Historial de Acciones</Text>
        <Text className="text-gray-500">Registro de actividad del sistema</Text>
      </View>

      <FlatList
        data={historial_acciones}
        keyExtractor={(item) => item.id}
        showsVerticalScrollIndicator={false}
        renderItem={({ item }) => (
          <GlassCard className="flex-row items-center justify-between py-4 mb-3 border-l-4 border-primary/50">
            <View className="flex-row items-center flex-1">
              <View className="bg-primary/20 p-2.5 rounded-full mr-4">
                <Ionicons name={item.icono as any || 'flash'} size={20} color="#00e5ff" />
              </View>
              <View className="flex-1">
                <Text className="text-white font-bold">{item.accion}</Text>
                <View className="flex-row items-center mt-0.5">
                  <Ionicons name="person-outline" size={10} color="#666" />
                  <Text className="text-gray-500 text-[10px] ml-1 uppercase">{item.usuario}</Text>
                </View>
              </View>
            </View>
            <View className="items-end">
              <Text className="text-gray-400 font-mono text-xs">{item.hora}</Text>
            </View>
          </GlassCard>
        )}
        ListEmptyComponent={
          <View className="items-center justify-center mt-20">
            <View className="bg-white/5 p-6 rounded-full mb-4">
                <Ionicons name="documents-outline" size={48} color="#333" />
            </View>
            <Text className="text-gray-500 italic">No hay acciones registradas aún</Text>
          </View>
        }
      />
    </View>
  );
}
