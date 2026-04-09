import React from 'react';
import { View, Text, ScrollView, TouchableOpacity } from 'react-native';
import { useGlobalStore } from '../store/useGlobalStore';
import { PremiumGauge } from '../components/PremiumGauge';
import { GlassCard } from '../components/GlassCard';
import { Ionicons } from '@expo/vector-icons';
import { useRouter } from 'expo-router';

export default function DetalleNivel() {
  const router = useRouter();
  const { nivel, pct, consumo_hoy, consumo_semana, conectado } = useGlobalStore();

  const getStatusColor = (p: number) => {
    if (p < 0.2) return '#ff3d57';
    if (p < 0.5) return '#f59e0b';
    return '#10b981';
  };

  const statusColor = getStatusColor(pct / 100);

  return (
    <ScrollView className="flex-1 bg-fondo p-4">
      <View className="flex-row items-center mb-6 mt-8">
        <TouchableOpacity 
          onPress={() => router.back()}
          className="w-10 h-10 items-center justify-center bg-white/5 rounded-full mr-4"
        >
          <Ionicons name="arrow-back" size={24} color="white" />
        </TouchableOpacity>
        <Text className="text-white text-2xl font-bold">Nivel del Tinaco</Text>
      </View>

      <GlassCard className="items-center py-8 mb-6 border-b-4" style={{ borderBottomColor: statusColor }}>
        <PremiumGauge pct={pct} nivel={nivel} />
        <View className="flex-row gap-8 mt-6 w-full px-8">
          <View className="flex-1 items-center">
            <Text className="text-gray-500 text-xs uppercase">Porcentaje</Text>
            <Text className="text-white text-xl font-black">{pct.toFixed(0)}%</Text>
          </View>
          <View className="flex-1 items-center border-x border-white/10">
            <Text className="text-gray-500 text-xs uppercase">Litros</Text>
            <Text style={{ color: statusColor }} className="text-xl font-black">{nivel.toFixed(0)} L</Text>
          </View>
          <View className="flex-1 items-center">
            <Text className="text-gray-500 text-xs uppercase">Capacidad</Text>
            <Text className="text-white text-xl font-black">1000 L</Text>
          </View>
        </View>
      </GlassCard>

      <Text className="text-gray-400 font-bold mb-4 ml-1">ESTADÍSTICAS DE CONSUMO</Text>

      <View className="gap-4">
        <GlassCard className="flex-row items-center p-5">
          <View className="bg-verde/20 p-3 rounded-2xl mr-4">
            <Ionicons name="today-outline" size={24} color="#10b981" />
          </View>
          <View className="flex-1">
            <Text className="text-white font-bold text-lg">Consumo Hoy</Text>
            <Text className="text-gray-500 text-xs">Total de agua utilizada hoy</Text>
          </View>
          <Text className="text-verde text-xl font-black">{consumo_hoy.toFixed(1)} L</Text>
        </GlassCard>

        <GlassCard className="flex-row items-center p-5">
          <View className="bg-primary/20 p-3 rounded-2xl mr-4">
            <Ionicons name="calendar-outline" size={24} color="#00e5ff" />
          </View>
          <View className="flex-1">
            <Text className="text-white font-bold text-lg">Consumo Semana</Text>
            <Text className="text-gray-500 text-xs">Total de agua utilizada esta semana</Text>
          </View>
          <Text className="text-primary text-xl font-black">{consumo_semana.toFixed(1)} L</Text>
        </GlassCard>
      </View>

      <View className="mt-8 flex-row items-center justify-center bg-white/5 p-4 rounded-2xl">
        <View className={`w-3 h-3 rounded-full mr-3 ${conectado ? 'bg-verde' : 'bg-rojo'}`} />
        <Text className="text-gray-400 font-medium">
          {conectado ? 'Sistema operando correctamente' : 'Sin conexión con el sensor'}
        </Text>
      </View>
      
      <View className="h-10" />
    </ScrollView>
  );
}
