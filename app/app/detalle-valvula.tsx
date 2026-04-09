import React from 'react';
import { View, Text, ScrollView, TouchableOpacity, FlatList } from 'react-native';
import { useGlobalStore } from '../store/useGlobalStore';
import { GlassCard } from '../components/GlassCard';
import { Ionicons } from '@expo/vector-icons';
import { useRouter } from 'expo-router';

export default function DetalleValvula() {
  const router = useRouter();
  const { valvula, toggleValvula, historial_valvula, conectado, registrarAccion } = useGlobalStore();

  const handleToggle = async () => {
    const success = await toggleValvula();
    if (success !== undefined) {
      registrarAccion(valvula ? 'Cierre de Suministro' : 'Apertura de Suministro', valvula ? 'lock-closed' : 'lock-open');
    }
  };

  return (
    <View className="flex-1 bg-fondo p-4">
      <View className="flex-row items-center mb-6 mt-8">
        <TouchableOpacity 
          onPress={() => router.back()}
          className="w-10 h-10 items-center justify-center bg-white/5 rounded-full mr-4"
        >
          <Ionicons name="arrow-back" size={24} color="white" />
        </TouchableOpacity>
        <Text className="text-white text-2xl font-bold">Electroválvula</Text>
      </View>

      <ScrollView showsVerticalScrollIndicator={false}>
          <GlassCard className="items-center py-10 mb-6 border-b-4" style={{ borderBottomColor: valvula ? '#00e5ff' : '#666' }}>
            <View className={`p-8 rounded-full mb-6 ${valvula ? 'bg-primary/20' : 'bg-white/5'}`}>
              <Ionicons name={valvula ? "lock-open" : "lock-closed"} size={80} color={valvula ? "#00e5ff" : "#666"} />
            </View>
            <Text className={`text-3xl font-black mb-1 ${valvula ? 'text-primary' : 'text-gray-500'}`}>
              {valvula ? 'ABIERTA' : 'CERRADA'}
            </Text>
            <Text className="text-gray-500 text-sm font-bold uppercase tracking-wider">
                {valvula ? 'Flujo de agua permitido' : 'Suministro cortado'}
            </Text>

            <TouchableOpacity 
                onPress={handleToggle}
                className={`mt-10 px-12 py-4 rounded-2xl shadow-lg ${valvula ? 'bg-rojo shadow-rojo/30' : 'bg-verde shadow-verde/30'}`}
            >
                <Text className="text-black font-black text-lg">
                    {valvula ? 'CERRAR AHORA' : 'ABRIR SUMINISTRO'}
                </Text>
            </TouchableOpacity>
          </GlassCard>

          <Text className="text-gray-400 font-bold mb-4 ml-1">HISTORIAL DE OPERACIONES</Text>

          <View className="gap-2 mb-10">
            {historial_valvula.length > 0 ? (
                historial_valvula.map((item, index) => (
                    <GlassCard key={index} className="flex-row items-center p-4">
                        <View className={`w-10 h-10 rounded-full items-center justify-center mr-4 ${item.accion === 'Abierta' ? 'bg-verde/20' : 'bg-rojo/20'}`}>
                            <Ionicons name={item.accion === 'Abierta' ? 'lock-open' : 'lock-closed'} size={18} color={item.accion === 'Abierta' ? '#10b981' : '#ff3d57'} />
                        </View>
                        <View className="flex-1">
                            <Text className="text-white font-bold">{item.accion === 'Abierta' ? 'Apertura de válvula' : 'Cierre de suministro'}</Text>
                            <Text className="text-gray-500 text-xs">Acción realizada localmente</Text>
                        </View>
                        <Text className="text-gray-400 font-mono text-xs">{item.hora}</Text>
                    </GlassCard>
                ))
            ) : (
                <GlassCard className="p-8 items-center">
                    <Text className="text-gray-600">No hay operaciones registradas</Text>
                </GlassCard>
            )}
          </View>
      </ScrollView>
    </View>
  );
}
