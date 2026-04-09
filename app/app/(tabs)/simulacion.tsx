import React from 'react';
import { View, Text, ScrollView, TouchableOpacity } from 'react-native';
import { useGlobalStore } from '../../store/useGlobalStore';
import { GlassCard } from '../../components/GlassCard';
import { Ionicons } from '@expo/vector-icons';

export default function SimulacionScreen() {
  const { 
    fuga, toggleFuga, 
    resetConsumos, 
    prototipo, setPrototipo, 
    registrarAccion 
  } = useGlobalStore();

  const handleSimularFuga = () => {
    toggleFuga();
    registrarAccion(fuga ? 'Fuga Resuelta' : 'Fuga Simulada', 'warning');
  };

  const PROTOS: Array<'Nakuy' | 'NakuyAdvanced' | 'NakuySmart'> = ['Nakuy', 'NakuyAdvanced', 'NakuySmart'];

  return (
    <View className="flex-1 bg-fondo p-4">
      <View className="mt-12 mb-6">
        <Text className="text-white text-3xl font-black">Panel de Simulación</Text>
        <Text className="text-gray-500">Herramientas para demostraciones y pruebas</Text>
      </View>

      <ScrollView showsVerticalScrollIndicator={false}>
        <GlassCard className="p-6 mb-6">
          <Text className="text-white font-bold text-lg mb-4">Estado Crítico</Text>
          <TouchableOpacity 
            onPress={handleSimularFuga}
            className={`flex-row items-center p-4 rounded-2xl border-2 ${fuga ? 'bg-red-500/20 border-red-500' : 'bg-white/5 border-transparent'}`}
          >
            <View className={`p-3 rounded-full mr-4 ${fuga ? 'bg-red-500' : 'bg-gray-700'}`}>
              <Ionicons name="water" size={24} color="white" />
            </View>
            <View className="flex-1">
              <Text className="text-white font-bold">{fuga ? 'DESACTIVAR FUGA' : 'SIMULAR FUGA'}</Text>
              <Text className="text-gray-400 text-xs text-pretty">Activa una alerta de flujo anómalo.</Text>
            </View>
          </TouchableOpacity>
        </GlassCard>

        <GlassCard className="p-6 mb-6">
          <Text className="text-white font-bold text-lg mb-4">Gestión de Datos</Text>
          <TouchableOpacity 
            onPress={() => {
                resetConsumos();
                registrarAccion('Consumos Reseteados', 'refresh');
            }}
            className="flex-row items-center p-4 rounded-2xl bg-white/5 mb-4"
          >
            <View className="bg-primary/20 p-3 rounded-full mr-4">
              <Ionicons name="trash-outline" size={24} color="#00e5ff" />
            </View>
            <View className="flex-1">
              <Text className="text-white font-bold">Resetear Consumos</Text>
              <Text className="text-gray-400 text-xs">Limpia el contador de hoy y la semana.</Text>
            </View>
          </TouchableOpacity>
        </GlassCard>

        <GlassCard className="p-6 mb-6">
          <Text className="text-white font-bold text-lg mb-4">Modelo de Dispositivo</Text>
          <View className="gap-y-3">
            {PROTOS.map(p => (
              <TouchableOpacity 
                key={p} 
                onPress={() => {
                    setPrototipo(p);
                    registrarAccion(`Cambiado a ${p}`, 'hardware-chip');
                }}
                className={`p-4 rounded-2xl border-2 ${prototipo === p ? 'bg-primary/10 border-primary' : 'bg-white/5 border-transparent'}`}
              >
                <View className="flex-row justify-between items-center">
                  <Text className={`font-bold ${prototipo === p ? 'text-primary' : 'text-white'}`}>{p}</Text>
                  {prototipo === p && <Ionicons name="checkmark-circle" size={20} color="#00e5ff" />}
                </View>
              </TouchableOpacity>
            ))}
          </View>
        </GlassCard>

        <View className="h-20" />
      </ScrollView>
    </View>
  );
}
