import { View, Text, Pressable, ScrollView, TouchableOpacity, Image } from 'react-native';
import { useGlobalStore } from '../../store/useGlobalStore';
import { PremiumGauge } from '../../components/PremiumGauge';
import { GlassCard } from '../../components/GlassCard';
import { Ionicons } from '@expo/vector-icons';
import { useRouter } from 'expo-router';

export default function TabsHome() {
  const router = useRouter();
  const { nivel, pct, flujo, valvula, toggleValvula, conectado, ultima_act, usuario, fuga, puede } = useGlobalStore();

  return (
    <ScrollView className="flex-1 bg-fondo p-4">
      <View className="flex-row justify-between items-center mb-6 mt-4">
        <View className="flex-row items-center">
          <Image 
            source={require('../../assets/logo.png')} 
            style={{ width: 45, height: 45, marginRight: 12 }}
            resizeMode="contain"
            className="rounded-lg"
          />
          <View>
            <Text className="text-gray-400 text-sm">Bienvenido,</Text>
            <Text className="text-white text-2xl font-bold">{usuario || 'Nakuy User'}</Text>
          </View>
        </View>
        <View className="flex-row items-center gap-3">
          <View className={`px-3 py-1 rounded-full ${conectado ? 'bg-verde/20' : 'bg-rojo/20'}`}>
            <Text className={`${conectado ? 'text-verde' : 'text-rojo'} text-xs font-bold`}>
              {conectado ? 'EN LÍNEA' : 'OFFLINE'}
            </Text>
          </View>
          <TouchableOpacity 
            onPress={() => router.push('/ajustes')}
            className="bg-surface p-2 rounded-full border border-white/10"
          >
            <Ionicons name="settings-outline" size={24} color="#00e5ff" />
          </TouchableOpacity>
        </View>
      </View>

      {fuga && (
        <TouchableOpacity 
          onPress={() => router.push('/detalle-fuga')}
          className="bg-rojo/20 border-2 border-rojo p-4 rounded-2xl mb-6 flex-row items-center"
        >
          <Ionicons name="warning" size={32} color="#ff3d57" />
          <View className="ml-4 flex-1">
            <Text className="text-rojo font-black text-lg">🚨 ¡FUGA DETECTADA!</Text>
            <Text className="text-white text-xs">Presiona para ver detalles y recomendaciones</Text>
          </View>
          <Ionicons name="chevron-forward" size={20} color="#ff3d57" />
        </TouchableOpacity>
      )}

      <TouchableOpacity onPress={() => router.push('/detalle-nivel')}>
        <GlassCard className="items-center py-6">
          <PremiumGauge pct={pct} nivel={nivel} />
          <Text className="text-gray-400 text-sm mt-2">{ultima_act}</Text>
          <Text className="text-primary text-xs font-bold mt-1">VER ESTADÍSTICAS →</Text>
        </GlassCard>
      </TouchableOpacity>

      <View className="flex-row gap-4 mb-4">
        <TouchableOpacity className="flex-1" onPress={() => router.push('/detalle-flujo')}>
          <GlassCard className="items-center justify-center py-6" style={{ flex: 1 }}>
            <Ionicons name="water-outline" size={24} color="#00e5ff" />
            <Text className="text-white text-lg font-bold mt-1">{flujo.toFixed(1)}</Text>
            <Text className="text-gray-500 text-xs">L/min</Text>
            <Text className="text-primary text-[10px] font-bold mt-2">ANÁLISIS →</Text>
          </GlassCard>
        </TouchableOpacity>

        {puede('ver_historial') && (
          <TouchableOpacity className="flex-1" onPress={() => router.push('/predictivo')}>
            <GlassCard 
              className="items-center justify-center py-6"
              style={{ flex: 1, borderColor: 'rgba(0, 229, 255, 0.3)', borderWidth: 1 }}
            >
              <View style={{ backgroundColor: 'rgba(0, 229, 255, 0.2)', padding: 8, borderRadius: 9999 }}>
                <Ionicons name="stats-chart" size={24} color="#00e5ff" />
              </View>
              <Text className="text-white text-sm font-bold mt-2 text-center">SISTEMA{"\n"}PREDICTIVO</Text>
              <Text className="text-primary text-[10px] font-bold mt-1">INTELIGENCIA →</Text>
            </GlassCard>
          </TouchableOpacity>
        )}
      </View>

      {puede('cerrar_suministro') && (
        <TouchableOpacity 
          onPress={() => router.push('/detalle-valvula')}
          className={`p-6 rounded-2xl flex-row items-center justify-between shadow-xl mb-4 ${valvula ? 'bg-secondary' : 'bg-rojo'}`}
        >
          <View className="flex-row items-center">
            <Ionicons name={valvula ? "lock-open-outline" : "lock-closed-outline"} size={28} color="white" />
            <View className="ml-4">
              <Text className="text-white font-bold text-lg">Electroválvula</Text>
              <Text className="text-white/70 text-sm">Historial y Control</Text>
            </View>
          </View>
          <Ionicons name="chevron-forward" size={20} color="white" />
        </TouchableOpacity>
      )}

      <View className="h-20" />
    </ScrollView>
  );
}
