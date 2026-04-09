import React from 'react';
import { View, Text, ScrollView, TouchableOpacity } from 'react-native';
import { useGlobalStore } from '../store/useGlobalStore';
import { GlassCard } from '../components/GlassCard';
import { Ionicons } from '@expo/vector-icons';
import { useRouter } from 'expo-router';

export default function DetalleFlujo() {
  const router = useRouter();
  const { flujo, fuga, conectado } = useGlobalStore();

  const getFlowStatus = (f: number) => {
    if (f === 0) return { label: 'Sin flujo', color: '#666', icon: 'water-outline' };
    if (f < 5) return { label: 'Flujo Normal', color: '#10b981', icon: 'water' };
    if (f < 10) return { label: 'Flujo Alto', color: '#f59e0b', icon: 'speedometer-outline' };
    return { label: 'Flujo Crítico', color: '#ff3d57', icon: 'alert-circle' };
  };

  const status = getFlowStatus(flujo);

  return (
    <ScrollView className="flex-1 bg-fondo p-4">
      <View className="flex-row items-center mb-6 mt-8">
        <TouchableOpacity 
          onPress={() => router.back()}
          className="w-10 h-10 items-center justify-center bg-white/5 rounded-full mr-4"
        >
          <Ionicons name="arrow-back" size={24} color="white" />
        </TouchableOpacity>
        <Text className="text-white text-2xl font-bold">Flujo de Agua</Text>
      </View>

      <GlassCard className="items-center py-10 mb-6 border-t-4" style={{ borderTopColor: status.color }}>
        <View className="bg-white/5 p-8 rounded-full mb-6">
          <Ionicons name={status.icon as any} size={80} color={status.color} />
        </View>
        <Text style={{ color: status.color }} className="text-4xl font-black mb-2">
          {flujo.toFixed(2)}
        </Text>
        <Text className="text-gray-400 text-lg uppercase tracking-widest font-bold">Litros por minuto</Text>
        
        <View className="w-full bg-white/5 h-4 rounded-full mt-10 px-1 justify-center">
            <View 
                className="h-2 rounded-full" 
                style={{ width: `${Math.min(flujo * 5, 100)}%`, backgroundColor: status.color }} 
            />
        </View>
      </GlassCard>

      <Text className="text-gray-400 font-bold mb-4 ml-1">ANÁLISIS EN TIEMPO REAL</Text>

      <View className="gap-4">
        <GlassCard className="p-5">
            <View className="flex-row items-center justify-between mb-4">
                <Text className="text-white font-bold">Estado del Sensor</Text>
                <View className="px-3 py-1 bg-verde/20 rounded-full">
                    <Text className="text-verde text-xs font-bold">ACTIVO</Text>
                </View>
            </View>
            <Text className="text-gray-500 text-sm">
                El sensor de flujo tipo YF-S201 está enviando pulsos correctamente. La calibración actual es de 450 pulsos por litro.
            </Text>
        </GlassCard>

        <GlassCard className="p-5">
            <View className="flex-row items-center justify-between mb-4">
                <Text className="text-white font-bold">Detección de Fugas</Text>
                <View className={`px-3 py-1 ${fuga ? 'bg-rojo/20' : 'bg-verde/20'} rounded-full`}>
                    <Text className={`${fuga ? 'text-rojo' : 'text-verde'} text-xs font-bold`}>
                        {fuga ? '¡DETECTADA!' : 'SISTEMA SEGURO'}
                    </Text>
                </View>
            </View>
            <Text className="text-gray-500 text-sm">
                {fuga 
                    ? 'Se ha detectado un flujo persistente sin demanda activa. Se recomienda cerrar la válvula principal.' 
                    : 'No se han detectado patrones de flujo irregulares en las últimas 12 horas.'}
            </Text>
        </GlassCard>
      </View>
      
      <View className="h-10" />
    </ScrollView>
  );
}
