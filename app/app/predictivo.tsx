import React, { useState, useEffect, useRef } from 'react';
import { View, Text, ScrollView, TouchableOpacity, Animated, Easing } from 'react-native';
import { useGlobalStore } from '../store/useGlobalStore';
import { GlassCard } from '../components/GlassCard';
import { Ionicons } from '@expo/vector-icons';
import { useRouter } from 'expo-router';

const MODOS = [
  { key: 'ahorro', label: 'Ahorro', emoji: '🔋', scan_seg: 10, espera_min: 30, bateria: '~7 días', precision: 'Baja', color: '#00e676', desc: '10 seg · cada 30 min', tip: 'Maximiza la vida de la batería' },
  { key: 'balanceado', label: 'Balanceado', emoji: '⚖️', scan_seg: 20, espera_min: 20, bateria: '~5 días', precision: 'Media', color: '#00e5ff', desc: '20 seg · cada 20 min', tip: 'Equilibrio entre precisión y energía' },
  { key: 'preciso', label: 'Preciso', emoji: '🎯', scan_seg: 30, espera_min: 10, bateria: '~5 días', precision: 'Alta', color: '#f59e0b', desc: '30 seg · cada 10 min', tip: 'Mayor detalle, más energía', default: true },
];

export default function SistemaPredictivo() {
  const router = useRouter();
  const { nivel, flujo } = useGlobalStore();
  
  const [modo, setModo] = useState('preciso');
  const [escaneando, setEscaneando] = useState(false);
  const [progreso, setProgreso] = useState(0);
  const [resultado, setResultado] = useState<any>(null);
  const [cuentaRegresiva, setCuentaRegresiva] = useState(0);
  
  const progressAnim = useRef(new Animated.Value(0)).current;

  const currentModo = MODOS.find(m => m.key === modo) || MODOS[2];

  const iniciarEscaneo = () => {
    if (escaneando) return;
    
    setEscaneando(true);
    setResultado(null);
    setProgreso(0);
    progressAnim.setValue(0);
    setCuentaRegresiva(currentModo.scan_seg);

    Animated.timing(progressAnim, {
      toValue: 1,
      duration: currentModo.scan_seg * 1000,
      easing: Easing.linear,
      useNativeDriver: false,
    }).start();

    const interval = setInterval(() => {
      setCuentaRegresiva(prev => {
        if (prev <= 1) {
          clearInterval(interval);
          finalizarEscaneo();
          return 0;
        }
        return prev - 1;
      });
    }, 1000);
  };

  const finalizarEscaneo = () => {
    setEscaneando(false);
    
    // Simulación de análisis
    const n_prom = nivel + (Math.random() * 10 - 5);
    const fl_prom = flujo + (Math.random() * 0.5 - 0.2);
    const dias = n_prom / (fl_prom * 60 * 24 * 0.3 || 1);
    
    setResultado({
      ts: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
      n_prom: n_prom.toFixed(0),
      fl_prom: fl_prom.toFixed(2),
      tendencia: fl_prom > 0.5 ? 'Consumo Activo' : 'Estable',
      autonomia: dias > 30 ? 'Suficiente' : `~${dias.toFixed(0)} días`,
      status: dias > 2 ? 'OK' : 'Bajo',
      color: dias > 2 ? '#10b981' : '#f59e0b'
    });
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
        <Text className="text-white text-2xl font-bold">Monitoreo Predictivo</Text>
      </View>

      <ScrollView showsVerticalScrollIndicator={false}>
        <GlassCard className="p-5 mb-6">
            <View className="flex-row items-center mb-4">
                <View className="bg-primary/20 p-3 rounded-2xl mr-4 border border-primary/30">
                    <Ionicons name="radio-outline" size={28} color="#00e5ff" />
                </View>
                <View className="flex-1">
                    <Text className="text-white font-bold text-lg">IA de Análisis</Text>
                    <Text className="text-gray-500 text-xs text-pretty">Escaneo inteligente para predecir el suministro.</Text>
                </View>
            </View>

            <View className="bg-white/5 rounded-2xl p-4 border border-white/5">
                <Text className="text-gray-400 text-xs font-bold uppercase mb-2">Estado del Escáner</Text>
                {escaneando ? (
                    <View>
                        <Text className="text-primary font-bold text-center mb-2">📡 Escaneando... {cuentaRegresiva}s</Text>
                        <View className="h-2 bg-white/10 rounded-full overflow-hidden">
                            <Animated.View 
                                className="h-full bg-primary"
                                style={{ width: progressAnim.interpolate({ inputRange: [0, 1], outputRange: ['0%', '100%'] }) }}
                            />
                        </View>
                    </View>
                ) : (
                    <View className="items-center">
                        <Text className="text-gray-500 italic">Listo para iniciar nuevo análisis</Text>
                        <TouchableOpacity 
                            onPress={iniciarEscaneo}
                            className="bg-primary mt-4 px-8 py-3 rounded-xl shadow-lg shadow-primary/30"
                        >
                            <Text className="text-black font-black">INICIAR ESCANEO</Text>
                        </TouchableOpacity>
                    </View>
                )}
            </View>
        </GlassCard>

        <Text className="text-gray-400 font-bold mb-4 ml-1">MODO DE PRECISIÓN</Text>
        <View className="gap-y-3 mb-6">
            {MODOS.map(m => (
                <TouchableOpacity key={m.key} onPress={() => !escaneando && setModo(m.key)}>
                    <GlassCard className={`flex-row items-center p-4 border-2 ${modo === m.key ? 'border-primary' : 'border-transparent'}`}>
                        <Text className="text-2xl mr-4">{m.emoji}</Text>
                        <View className="flex-1">
                            <View className="flex-row items-center">
                                <Text className="text-white font-bold">{m.label}</Text>
                                <Text className="text-gray-600 text-[10px] ml-2 font-black uppercase">🔋 {m.bateria}</Text>
                            </View>
                            <Text className="text-gray-500 text-xs">{m.tip}</Text>
                        </View>
                        <Ionicons name={modo === m.key ? "radio-button-on" : "radio-button-off"} size={20} color={modo === m.key ? "#00e5ff" : "#333"} />
                    </GlassCard>
                </TouchableOpacity>
            ))}
        </View>

        {resultado && (
            <View>
                <Text className="text-gray-400 font-bold mb-4 ml-1">RESULTADO DEL ANÁLISIS</Text>
                <GlassCard className="p-6 mb-10 border-t-4" style={{ borderTopColor: resultado.color }}>
                    <View className="flex-row justify-between items-center mb-6">
                        <View className="flex-row items-center">
                            <Ionicons name="analytics" size={20} color="#00e5ff" />
                            <Text className="text-white font-bold ml-2">Reporte IA</Text>
                        </View>
                        <Text className="text-gray-500 font-mono text-xs">{resultado.ts}</Text>
                    </View>

                    <View className="gap-y-4">
                        <View className="flex-row justify-between">
                            <Text className="text-gray-400">Nivel Promedio</Text>
                            <Text className="text-white font-bold">{resultado.n_prom} L</Text>
                        </View>
                        <View className="flex-row justify-between">
                            <Text className="text-gray-400">Tendencia</Text>
                            <Text className="text-white font-bold">{resultado.tendencia}</Text>
                        </View>
                        <View className="flex-row justify-between items-center border-t border-white/10 pt-4">
                            <Text className="text-white font-black text-lg">AUTONOMÍA</Text>
                            <Text style={{ color: resultado.color }} className="text-2xl font-black">{resultado.autonomia}</Text>
                        </View>
                    </View>
                </GlassCard>
            </View>
        )}
        
        <View className="h-10" />
      </ScrollView>
    </View>
  );
}
