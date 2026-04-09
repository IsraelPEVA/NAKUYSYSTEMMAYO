import React from 'react';
import { View, Text, ScrollView, TouchableOpacity } from 'react-native';
import { useGlobalStore } from '../store/useGlobalStore';
import { GlassCard } from '../components/GlassCard';
import { Ionicons } from '@expo/vector-icons';
import { useRouter } from 'expo-router';

export default function DetalleFuga() {
  const router = useRouter();
  const { fuga, toggleValvula, valvula } = useGlobalStore();

  return (
    <ScrollView className="flex-1 bg-fondo p-4">
      <View className="flex-row items-center mb-6 mt-8">
        <TouchableOpacity 
          onPress={() => router.back()}
          className="w-10 h-10 items-center justify-center bg-white/5 rounded-full mr-4"
        >
          <Ionicons name="arrow-back" size={24} color="white" />
        </TouchableOpacity>
        <Text className="text-white text-2xl font-bold">Detalle de Fuga</Text>
      </View>

      <View className="items-center mb-8">
        <View className="bg-rojo/10 p-8 rounded-full border-4 border-rojo/30 mb-4">
          <Ionicons name="warning" size={100} color="#ff3d57" />
        </View>
        <Text className="text-rojo text-3xl font-black">¡ALERTA CRÍTICA!</Text>
        <Text className="text-white/60 text-center mt-2 px-8">
            El sistema ha detectado una pérdida constante de presión y flujo irregular.
        </Text>
      </View>

      <GlassCard className="p-6 mb-6 border-l-4 border-rojo">
        <Text className="text-white font-bold text-lg mb-4">Acciones Recomendadas</Text>
        
        <View className="gap-y-4">
            <View className="flex-row items-start">
                <View className="bg-rojo/20 w-8 h-8 rounded-full items-center justify-center mr-3 mt-1">
                    <Text className="text-rojo font-bold">1</Text>
                </View>
                <View className="flex-1">
                    <Text className="text-white font-bold">Cerrar Válvula</Text>
                    <Text className="text-gray-500 text-xs">Corte el suministro de inmediato para evitar desperdicio.</Text>
                </View>
            </View>

            <View className="flex-row items-start">
                <View className="bg-primary/20 w-8 h-8 rounded-full items-center justify-center mr-3 mt-1">
                    <Text className="text-primary font-bold">2</Text>
                </View>
                <View className="flex-1">
                    <Text className="text-white font-bold">Revisar Tuberías</Text>
                    <Text className="text-gray-500 text-xs">Inspeccione las conexiones cercanas al sensor y flotador.</Text>
                </View>
            </View>

            <View className="flex-row items-start">
                <View className="bg-verde/20 w-8 h-8 rounded-full items-center justify-center mr-3 mt-1">
                    <Text className="text-verde font-bold">3</Text>
                </View>
                <View className="flex-1">
                    <Text className="text-white font-bold">Resetear Alerta</Text>
                    <Text className="text-gray-500 text-xs">Una vez solucionado, reinicie el monitoreo desde ajustes.</Text>
                </View>
            </View>
        </View>
      </GlassCard>

      {valvula && (
        <TouchableOpacity 
            onPress={() => toggleValvula()}
            className="bg-rojo p-5 rounded-2xl flex-row items-center justify-center shadow-xl shadow-rojo/40"
        >
            <Ionicons name="lock-closed" size={24} color="black" />
            <Text className="text-black font-black text-lg ml-3">CERRAR VALVULA AHORA</Text>
        </TouchableOpacity>
      )}

      <View className="h-10" />
    </ScrollView>
  );
}
